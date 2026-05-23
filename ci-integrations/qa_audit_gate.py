#!/usr/bin/env python3
"""
qa_audit_gate.py - CI/CD Quality Assurance Audit Gate.
Runs the QA Agent prompt against git changes, VISION_MISSION.md, and AGENTS.md,
failing the build if the audit fails or blocks.
"""

import argparse
import json
import os
import re
import subprocess
import sys
import urllib.request
import urllib.error

def run_git_command(args):
    """Runs a git command and returns its output, or None on failure."""
    try:
        result = subprocess.run(
            args, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, check=True
        )
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        print(f"Git command failed: {' '.join(args)}", file=sys.stderr)
        print(f"Error: {e.stderr}", file=sys.stderr)
        return None
    except FileNotFoundError:
        print("Git executable not found in PATH", file=sys.stderr)
        return None

def get_git_diff(target):
    """Gets the diff against target branch/commit."""
    # Ensure target is valid/exists
    # Check if target exists in remote or local
    exists = run_git_command(["git", "rev-parse", "--verify", target])
    if not exists:
        # Fallback to local main if origin/main doesn't exist
        fallback = "main" if target == "origin/main" else "HEAD~1"
        print(f"Warning: Target '{target}' not found. Falling back to '{fallback}'.")
        target = fallback
    
    return run_git_command(["git", "diff", target])

def read_file(path):
    """Reads a file and returns its content, or empty string on failure."""
    if not path or not os.path.exists(path):
        print(f"Warning: File not found at '{path}'")
        return ""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        print(f"Error reading file '{path}': {e}", file=sys.stderr)
        return ""

def call_anthropic(system_prompt, user_content, api_key, model):
    """Calls the Anthropic Messages API using standard urllib."""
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
        "messages": [
            {"role": "user", "content": user_content}
        ]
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
            return res_data["content"][0]["text"]
    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8")
        print(f"Anthropic API HTTP Error {e.code}: {error_body}", file=sys.stderr)
        sys.exit(2)
    except Exception as e:
        print(f"Anthropic API connection error: {e}", file=sys.stderr)
        sys.exit(2)

def call_openai(system_prompt, user_content, api_key, model):
    """Calls the OpenAI Chat Completions API using standard urllib."""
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
        "temperature": 0.1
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
            return res_data["choices"][0]["message"]["content"]
    except urllib.error.HTTPError as e:
        error_body = e.read().decode("utf-8")
        print(f"OpenAI API HTTP Error {e.code}: {error_body}", file=sys.stderr)
        sys.exit(2)
    except Exception as e:
        print(f"OpenAI API connection error: {e}", file=sys.stderr)
        sys.exit(2)

def evaluate_audit_result(report_text):
    """
    Evaluates the audit report text to determine if it passed or failed.
    Looks for FAILED or BLOCKED markers.
    """
    # Look for explicit failures in specific fields like Auditing Result or Release Readiness
    # e.g., "Auditing Result: FAILED" or "Release Readiness Recommendation: FAILED"
    lines = report_text.splitlines()
    failed = False
    blocked = False
    
    for line in lines:
        upper_line = line.upper()
        # Check for Audit Result or Readiness patterns
        if "AUDITING RESULT" in upper_line or "RELEASE READINESS" in upper_line or "RESULT:" in upper_line:
            if "FAILED" in upper_line:
                failed = True
            if "BLOCKED" in upper_line:
                blocked = True
                
    # Direct substring search as fallback
    if not failed and not blocked:
        # Check if there is an explicit FAILING header or text block
        # We search for "AUDITING RESULT: FAILED" or similar explicitly
        match_fail = re.search(r'(?:AUDITING RESULT|RELEASE READINESS|RECOMMENDATION)\s*:\s*(FAILED|BLOCKED|REJECTED)', report_text, re.IGNORECASE)
        if match_fail:
            status = match_fail.group(1).upper()
            if status in ("FAILED", "REJECTED"):
                failed = True
            elif status == "BLOCKED":
                blocked = True

    return not (failed or blocked), "FAILED" if failed else ("BLOCKED" if blocked else "PASSED")

def main():
    parser = argparse.ArgumentParser(description="Run QA Auditing Gate on Git changes.")
    parser.add_argument("--qa-prompt", required=True, help="Path to the QA Agent Prompt file.")
    parser.add_argument("--vision-mission", default="VISION_MISSION.md", help="Path to VISION_MISSION.md")
    parser.add_argument("--agents-rules", default="AGENTS.md", help="Path to AGENTS.md")
    parser.add_argument("--diff-target", default="origin/main", help="Target branch/commit to diff against")
    parser.add_argument("--provider", choices=["anthropic", "openai", "auto"], default="auto", help="LLM Provider")
    parser.add_argument("--model", help="LLM Model name")
    
    args = parser.parse_args()

    # Verify files
    for path in (args.qa_prompt, args.vision_mission, args.agents_rules):
        if path and not os.path.exists(path):
            # Try prepending repo root if relative path fails in current context
            # We assume current directory is repository root in standard execution
            pass

    # Read context files
    qa_instructions = read_file(args.qa_prompt)
    if not qa_instructions:
        print(f"Error: QA prompt file is empty or missing: {args.qa_prompt}", file=sys.stderr)
        sys.exit(3)
        
    vision_mission = read_file(args.vision_mission)
    agents_rules = read_file(args.agents_rules)
    
    # Read Git Diff
    git_diff = get_git_diff(args.diff_target)
    if not git_diff:
        print("Warning: Git diff is empty. Auditing empty change.")
        git_diff = "No changes (empty diff)."

    # Determine provider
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
            sys.exit(4)

    # Compile prompt content
    user_content = f"""Here is the project's VISION_MISSION.md context:
<VISION_MISSION>
{vision_mission}
</VISION_MISSION>

Here is the project's AGENTS.md context:
<AGENTS>
{agents_rules}
</AGENTS>

Here is the git diff of the proposed changes for the feature under audit:
<GIT_DIFF>
{git_diff}
</GIT_DIFF>

Please run the audit according to your role instructions. Perform code review and verify if you find any failures or halting rules, security defects, or missing tests. Output your complete QA Audit Report.
"""

    print("=" * 60)
    print(f"Initiating QA Audit using {provider.upper()}...")
    print("=" * 60)

    # Call LLM
    if provider == "anthropic":
        if not anthropic_key:
            print("Error: ANTHROPIC_API_KEY environment variable is not set.", file=sys.stderr)
            sys.exit(4)
        report = call_anthropic(qa_instructions, user_content, anthropic_key, args.model)
    else:
        if not openai_key:
            print("Error: OPENAI_API_KEY environment variable is not set.", file=sys.stderr)
            sys.exit(4)
        report = call_openai(qa_instructions, user_content, openai_key, args.model)

    print("\n--- QA AUDIT REPORT ---")
    print(report)
    print("-----------------------\n")

    # Evaluate Result
    passed, status = evaluate_audit_result(report)
    if passed:
        print(f"🎉 QA Audit PASSED! The changes are ready to merge.")
        sys.exit(0)
    else:
        print(f"❌ QA Audit FAILED! Status: {status}.", file=sys.stderr)
        print("Please address the defects and halting rule failures identified by the QA Agent.", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
