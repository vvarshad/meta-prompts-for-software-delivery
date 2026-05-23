#!/usr/bin/env python3
"""
sample_agent_pipeline.py - Programmatic Agent Chaining Pipeline.
Demonstrates how to chain Meta-Prompt agents (PM -> Architect -> Engineer -> QA)
programmatically to deliver a software feature from a product idea.
"""

import argparse
import json
import os
import sys
import urllib.request
import urllib.error

def read_file(path):
    """Reads a file and returns its content, or empty string on failure."""
    if not path or not os.path.exists(path):
        return ""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        print(f"Error reading file '{path}': {e}", file=sys.stderr)
        return ""

def write_file(path, content):
    """Writes content to a file, creating directories if needed."""
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"Artifact saved: {path}")
    except Exception as e:
        print(f"Error writing file '{path}': {e}", file=sys.stderr)

def call_llm(system_prompt, user_content, provider, api_key, model):
    """Standard HTTP call helper for Anthropic and OpenAI using urllib."""
    if provider == "anthropic":
        url = "https://api.anthropic.com/v1/messages"
        headers = {
            "x-api-key": api_key,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json"
        }
        data = {
            "model": model or "claude-3-5-sonnet-20241022",
            "max_tokens": 4096,
            "system": system_prompt,
            "messages": [{"role": "user", "content": user_content}],
            "temperature": 0.2
        }
    else:
        url = "https://api.openai.com/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        }
        data = {
            "model": model or "gpt-4o",
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_content}
            ],
            "temperature": 0.2
        }

    req = urllib.request.Request(
        url,
        data=json.dumps(data).encode("utf-8"),
        headers=headers,
        method="POST"
    )
    
    try:
        with urllib.request.urlopen(req) as response:
            res_data = json.loads(response.read().decode("utf-8"))
            if provider == "anthropic":
                return res_data["content"][0]["text"]
            else:
                return res_data["choices"][0]["message"]["content"]
    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8")
        print(f"API HTTP Error {e.code}: {error_body}", file=sys.stderr)
        raise e
    except Exception as e:
        print(f"Connection error: {e}", file=sys.stderr)
        raise e

def main():
    parser = argparse.ArgumentParser(description="Run a programmatic agent pipeline.")
    parser.add_argument("--idea", required=True, help="The initial feature idea description.")
    parser.add_argument("--prompts-dir", default="examples/fincore_financial_platform/prompts", help="Directory containing agents prompts.")
    parser.add_argument("--output-dir", default="orchestrations/output", help="Directory to save generated artifacts.")
    parser.add_argument("--provider", choices=["anthropic", "openai", "auto"], default="auto", help="LLM Provider")
    parser.add_argument("--model", help="LLM Model name override")
    
    args = parser.parse_args()

    # Determine provider & API key
    provider = args.provider
    anthropic_key = os.environ.get("ANTHROPIC_API_KEY")
    openai_key = os.environ.get("OPENAI_API_KEY")
    
    if provider == "auto":
        if anthropic_key:
            provider = "anthropic"
        elif openai_key:
            provider = "openai"
        else:
            print("Error: Neither ANTHROPIC_API_KEY nor OPENAI_API_KEY environment variables are set.", file=sys.stderr)
            sys.exit(1)

    api_key = anthropic_key if provider == "anthropic" else openai_key
    model = args.model or ("claude-3-5-sonnet-20241022" if provider == "anthropic" else "gpt-4o")

    # Read base contexts
    vision_mission = read_file("VISION_MISSION.md")
    agents_rules = read_file("AGENTS.md")
    
    base_context = f"""
---
## Reference Context
### VISION_MISSION.md:
{vision_mission}

### AGENTS.md:
{agents_rules}
---
"""

    print("=" * 60)
    print(f"🚀 Starting Agent Pipeline with Product Idea: '{args.idea}'")
    print(f"Using Provider: {provider.upper()} | Model: {model}")
    print("=" * 60)

    # -------------------------------------------------------------
    # Step 1: Product Manager Agent
    # -------------------------------------------------------------
    print("\n[Step 1] Activating PM Agent (Requirements Analysis)...")
    pm_prompt = read_file(os.path.join(args.prompts_dir, "01-PM-Agent-requirements-prompt.md"))
    if not pm_prompt:
        print("Error: PM Agent prompt not found.")
        sys.exit(1)
        
    pm_system = pm_prompt + base_context
    pm_user = f"Please draft a Product Requirements Document (PRD) for this feature idea:\n{args.idea}"
    
    try:
        prd_content = call_llm(pm_system, pm_user, provider, api_key, model)
        write_file(os.path.join(args.output_dir, "01_prd.md"), prd_content)
    except Exception as e:
        print(f"PM Agent execution failed: {e}")
        sys.exit(1)

    # -------------------------------------------------------------
    # Step 2: Architect Agent
    # -------------------------------------------------------------
    print("\n[Step 2] Activating Architect Agent (System Design)...")
    arch_prompt = read_file(os.path.join(args.prompts_dir, "02-Architect-Agent-design-prompt.md"))
    if not arch_prompt:
        print("Error: Architect Agent prompt not found.")
        sys.exit(1)

    arch_system = arch_prompt + base_context
    arch_user = f"Please create a Technical Design Document (TDD) based on this PRD:\n{prd_content}"
    
    try:
        tdd_content = call_llm(arch_system, arch_user, provider, api_key, model)
        write_file(os.path.join(args.output_dir, "02_tdd.md"), tdd_content)
    except Exception as e:
        print(f"Architect Agent execution failed: {e}")
        sys.exit(1)

    # -------------------------------------------------------------
    # Step 3: Engineer Agent
    # -------------------------------------------------------------
    print("\n[Step 3] Activating Engineer Agent (Implementation)...")
    eng_prompt = read_file(os.path.join(args.prompts_dir, "03-Expert-Engineer-Agent-implementer-prompt.md"))
    if not eng_prompt:
        print("Error: Engineer Agent prompt not found.")
        sys.exit(1)

    eng_system = eng_prompt + base_context
    eng_user = f"Please implement the source code files and unit tests based on this design document:\n{tdd_content}"
    
    try:
        code_content = call_llm(eng_system, eng_user, provider, api_key, model)
        write_file(os.path.join(args.output_dir, "03_implementation.md"), code_content)
    except Exception as e:
        print(f"Engineer Agent execution failed: {e}")
        sys.exit(1)

    # -------------------------------------------------------------
    # Step 4: QA Agent
    # -------------------------------------------------------------
    print("\n[Step 4] Activating QA Agent (Verification Audit)...")
    qa_prompt = read_file(os.path.join(args.prompts_dir, "04-QA-Agent-verification-prompt.md"))
    if not qa_prompt:
        print("Error: QA Agent prompt not found.")
        sys.exit(1)

    qa_system = qa_prompt + base_context
    qa_user = f"""Please perform an independent QA verification audit.
Analyze this implementation against the TDD.

### Technical Design Document (TDD):
{tdd_content}

### Implementation & Tests:
{code_content}
"""

    try:
        audit_content = call_llm(qa_system, qa_user, provider, api_key, model)
        write_file(os.path.join(args.output_dir, "04_audit_report.md"), audit_content)
    except Exception as e:
        print(f"QA Agent execution failed: {e}")
        sys.exit(1)

    print("\n" + "=" * 60)
    print("🎉 Pipeline Execution Complete!")
    print(f"All artifacts saved successfully in '{args.output_dir}/'")
    print("=" * 60)

if __name__ == "__main__":
    main()
