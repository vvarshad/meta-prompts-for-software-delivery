# Meta-Prompt for Software Delivery: The Open-Source AI Prompt Engineering Framework

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**Stop relying on generic AI coding prompts.** Transform your repository into a highly-disciplined AI development ecosystem using this open-source meta-prompt framework. 

This repository provides a battle-tested **meta-prompt** designed to teach AI assistants (like Cursor, GitHub Copilot, JetBrains AI, and Claude) how to generate a custom, project-aware "AI operating system" tailored to your exact tech stack, architecture, and testing rules.

---

### ⭐ **If you find this project useful, please consider giving it a star! It helps others find it and helps the community build better AI workflows.** ⭐

---

## The Problem: Why Generic AI Prompts Fail
Many software engineers, product managers, and development teams struggle to get consistent, high-quality code from AI coding assistants. 

When you ask an AI to "build this feature" using a basic prompt, you often encounter:
- **Hallucinations:** The AI invents libraries or patterns that don't exist in your project.
- **Architectural Drift:** The AI ignores your established system architecture and introduces conflicting designs.
- **Skipped Tests:** The AI writes raw implementation code but ignores your CI/CD test coverage requirements.
- **Documentation Rot:** The AI fails to update product requirements, API contracts, or architecture decision records (ADRs).

Generic AI prompts fail on complex projects because they lack deep context, architectural boundaries, and operational discipline.

## The Solution: A Context-Aware Meta-Prompt
This repository introduces the **"meta-prompt" approach**. Instead of giving the AI a generic task prompt, you provide it with our meta-prompt. 

The meta-prompt instructs the AI to act as a **Principal AI Workflow Architect**. It inspects your repository's actual architecture, technologies, and documentation constraints, and then generates a custom suite of role-based prompts (e.g., PM Agent, Architect Agent, Implementer Agent) specifically designed for your codebase.

### Key Benefits
- **Customized for Your Stack:** The generated prompts understand your specific frameworks (e.g., Spring Boot, React, Go) and enforce your conventions.
- **Role-Based Workflow:** Separates concerns into distinct AI agents (Master Architect, Product Manager, Architect, Engineer, QA) for a structured delivery pipeline.
- **Enforced Discipline:** Mandates test-driven execution, security checks, and strict adherence to your existing architecture.
- **Documentation-Driven:** Ensures that master documents, feature trackers, and API contracts remain the single source of truth.

## How It Works: The Bootstrapping Concept

This framework is designed to help you generate a custom AI operating system (the `prompts/` folder) for **your own target project**. 

To do this, you need to:
1. **Bring the Meta-Prompt / Rules into your project workspace.**
2. **Provide context about your project** (e.g., your tech stack, project goals) using files like `VISION_MISSION.md` or `AGENTS.md` in your project root (see templates in [`templates/`](templates/)).
3. **Instruct the AI to generate the prompts** based on that context.

---

## Quick Start: Set Up Your Own Project

Follow these steps inside **your target project's repository** (the codebase where you want to use the prompts):

### Option A: Automated Initialisation via `init.sh` (Recommended)

You can use the interactive bootstrapping script to automatically configure editor rules and initialize template files in your target project.

1. **Run the initializer script** from the root of this repository:
   ```bash
   ./init.sh
   ```
2. **Follow the interactive prompts** to:
   - Specify your target project directory.
   - Select your preferred IDE rules (Cursor, Claude Code, Windsurf, GitHub Copilot, or All).
   - Copy the base `VISION_MISSION.md` and `AGENTS.md` context files.

*Tip: For CI/CD automation or scripting, run non-interactively using CLI flags:*
```bash
./init.sh --target /path/to/project --ide all --templates --yes
```

---

### Option B: Manual Rules Copy for AI Editors (Cursor, Claude Code, Windsurf, Copilot)

If you are using a modern AI-native editor and prefer manual setup, you can copy the pre-configured rules directories directly:

1. **Copy the rules folder(s) to your project root:**
   - For **Cursor**: Copy the [`.cursor/rules/`](.cursor/rules/) directory from this repository into your project root.
   - For **Claude Code**: Copy the [`.claude/rules/`](.claude/rules/) directory from this repository into your project root.
   - For **Windsurf (Cascade)**: Copy the [`.windsurf/rules/`](.windsurf/rules/) directory from this repository into your project root.
   - For **GitHub Copilot**: Copy the [`.github/copilot-instructions.md`](.github/copilot-instructions.md) file from this repository into your project root.
   - For **Antigravity IDE / Agentic Tools**: Ensure the Cursor or Claude rules directories from this repository are copied into your workspace root.

2. **Add Your Project Context:**
   Create a `VISION_MISSION.md` and/or `AGENTS.md` file in the root of **your project** (use templates from [`templates/`](templates/) for reference). This serves as the source of truth describing your stack, guidelines, and goals. You can also view concrete examples under [`examples/`](examples/).

3. **Trigger the Generator:**
   Open the AI chat / agent within **your project's workspace** and type:
   > *"Analyze this repository and generate a custom AI prompt suite under prompts/ based on the meta-prompt guidelines."*
   
   *(The AI editor will automatically read the copied rules, inspect your repository files/structure, and output your tailored prompts directly into a new `prompts/` folder.)*

---

### Option C: Manual Copy-Paste (Any IDE / Web Chat)

If your IDE does not support auto-loading project-level rule files, follow the manual workflow:

1. **Add Your Project Context:**
   In the root of **your project**, create a file like `VISION_MISSION.md` or `AGENTS.md` (see templates in [`templates/`](templates/)) detailing your tech stack and architectural rules. Refer to [`examples/`](examples/) for concrete examples.

2. **Copy the Meta-Prompt:** 
   Open [`generic_prompts_creator_for_AI_agents.md`](generic_prompts_creator_for_AI_agents.md) in **this** repository and copy its entire content.

3. **Provide Context to the AI:**
   Open your AI assistant chat (e.g. JetBrains AI, ChatGPT, Claude.ai web) within **your project's workspace**. Ensure the AI has context/indexing of your project files (including the newly created `VISION_MISSION.md` or `AGENTS.md`).

4. **Run the Meta-Prompt:**
   Paste the copied meta-prompt into the AI chat and execute it. 

5. **Save the Output:**
   The AI will generate your project-specific prompts. Copy those prompt files and save them inside a new `prompts/` folder in your project root (e.g., `prompts/00-Master-Architecture-Agent.md`, `prompts/01-PM-Agent-requirements-prompt.md`, etc.).

## Example Workflow (What You Get)

Once you run the meta-prompt, the AI will generate a structured directory of prompts (see the [`examples/fincore_financial_platform/prompts/`](examples/fincore_financial_platform/prompts/) or [`examples/python_fastapi_service/prompts/`](examples/python_fastapi_service/prompts/) folders for real enterprise-grade examples). 

A typical generated workflow enforces a rigorous, multi-agent delivery pipeline:

1. **`00-Master-Architecture-Agent.md`**: Run this prompt first when establishing the project or when proposing major structural changes. This agent acts as a Distinguished Systems Architect, defining the global boundaries, zero-trust policies, and generating Architecture Decision Records (ADRs).
2. **`01-PM-Agent-requirements-prompt.md`**: Use this prompt to define a new feature request. The AI acts as a Product Manager, analyzing the request against the product vision (`VISION_MISSION.md`) and generating a precise Feature Specification (PRD) with BDD Acceptance Criteria.
3. **`02-Architect-Agent-design-prompt.md`**: Run this to design the technical solution. The AI bridges the PRD and the Master Architecture, creating a Technical Design Document (TDD) with API contracts and Mermaid.js diagrams. It strictly enforces that no new technologies are introduced without an ADR.
4. **`03-Expert-Engineer-Agent-implementer-prompt.md`**: Provide this prompt to your coding assistant to write the actual code. The AI executes test-driven development based on the approved design, strictly adhering to the security and coverage mandates defined in your repository (e.g., `AGENTS.md`).
5. **`04-QA-Agent-verification-prompt.md`**: Use this prompt for an independent audit before merging. The AI reviews the implementation against the original PRD and TDD, checking for missing edge cases, PII leakage, or architectural deviations.

## Make It Your Own: Customization & Specialist Roles

The generated prompt suite is a starting point. **You are encouraged to customize, tweak, and expand it** to fit the unique realities of your team and your product.

If your project has unique boundaries, do not hesitate to ask the meta-prompt (or manually add) specific specialist roles. For example:
- **`05-DBA-Agent-prompt.md`**: If your project involves complex data migrations or highly regulated data retention rules.
- **`06-DevOps-Agent-prompt.md`**: If your codebase heavily relies on Kubernetes configuration, CI/CD pipeline scripting, or Terraform infrastructure as code.
- **`07-Security-Auditor-Agent-prompt.md`**: If you operate in a high-compliance domain (like healthcare or fintech) and require specialized penetration testing or compliance checks before release.

The goal is to encode *your* project's exact truth into these files. If a rule is constantly broken by the AI, add that rule to the relevant agent prompt!

## The Rule Enforcement Feedback Loop

A crucial aspect of this framework is its self-correcting cycle. When AI agents make mistakes or miss project constraints:
1. **Identify the Gap**: Pinpoint the constraint, rule, or test coverage requirement that the AI missed.
2. **Update Context**: Translate this constraint into a clear instruction and add it to your project's custom `AGENTS.md` (e.g., under Coding Rules, Security, or Testing).
3. **Regenerate Prompts**: Run the meta-prompt generator again to output updated prompts that inherit these rules.
4. **Deploy Rules**: Execute `./init.sh` to sync the updated rules directly to your editor configuration (`.cursor/`, `.claude/`, `.windsurf/`, or `.github/copilot-instructions.md`).

This establishes a robust, self-correcting loop that permanently protects your codebase from recurring AI engineering errors.

## Deep Dive & Usage Guide
For a comprehensive understanding of how this framework works, why it's necessary for serious software delivery, and how to structure your project to get the best results, read the **[Comprehensive Usage Guide](generic_prompts_creator_for_AI_agents_usage.md)**.

## What's Included in This Repository
- 📄 [`generic_prompts_creator_for_AI_agents.md`](generic_prompts_creator_for_AI_agents.md): The core meta-prompt.
- 📘 [`generic_prompts_creator_for_AI_agents_usage.md`](generic_prompts_creator_for_AI_agents_usage.md): The detailed usage guide and philosophy.
- ⚡ [`init.sh`](init.sh): Interactive bootstrapping CLI script to configure IDE rules and templates.
- 🤖 **Auto-Loading AI Rules**:
  - [`.cursor/rules/`](.cursor/rules/): Pre-configured `.mdc` rules for Cursor.
  - [`.claude/rules/`](.claude/rules/): Pre-configured rules for Claude Code.
  - [`.windsurf/rules/`](.windsurf/rules/): Pre-configured rules for Windsurf.
  - [`.github/copilot-instructions.md`](.github/copilot-instructions.md): System instructions for GitHub Copilot.
- 📂 [`templates/`](templates/):
  - `VISION_MISSION.md` / `AGENTS.md`: Context templates for custom setup.
  - [`stacks/`](templates/stacks/): Tech-stack specific templates (FastAPI, Node/TS, Go, Rust) for configuring `AGENTS.md`.
- 📂 [`ci-integrations/`](ci-integrations/): Configuration and Python gate script to run QA audits in CI/CD pipelines (blocking failures at PR time).
- 📂 [`orchestrations/`](orchestrations/): Programmatic agent pipeline (`sample_agent_pipeline.py`) to chain PM -> Architect -> Engineer -> QA prompts automatically.
- 📂 `examples/`: 
  - [`fincore_financial_platform/`](examples/fincore_financial_platform/): Complete example of a Kotlin/Spring Boot project featuring `VISION_MISSION.md`, `AGENTS.md`, and its generated AI prompt suite.
  - [`python_fastapi_service/`](examples/python_fastapi_service/): Complete example of a Python FastAPI project featuring `VISION_MISSION.md`, `AGENTS.md`, and its generated AI prompt suite.

## Advanced Framework Integrations

Take AI-assisted development a step further by automating validation gates and programmatic prompt chaining:

### 🛡️ Automated CI/CD Quality Gate
Ensure that all pull requests are audited by the QA Agent before merging. The [`ci-integrations/`](ci-integrations/) folder provides:
- [qa_audit_gate.py](file:///Users/varshad/Developer/Projects/meta-prompts-for-software-delivery/ci-integrations/qa_audit_gate.py): A Python script that retrieves your code diff, reads the project rules (`AGENTS.md` / `VISION_MISSION.md`), and invokes the QA Verification prompt via Claude or GPT API. It exits with code `1` if defects or halting rules are triggered.
- [github-action-qa-audit.yml](file:///Users/varshad/Developer/Projects/meta-prompts-for-software-delivery/ci-integrations/github-action-qa-audit.yml): A GitHub Actions workflow template to run this check on every Pull Request.

### 🔗 Programmatic Agent Pipeline
For fully automated feature generation, the [`orchestrations/`](orchestrations/) folder contains [sample_agent_pipeline.py](file:///Users/varshad/Developer/Projects/meta-prompts-for-software-delivery/orchestrations/sample_agent_pipeline.py).
This script chains the generated prompts sequentially:
1. Feeds a **Product Idea** to the PM Agent to create a `PRD`.
2. Feeds the `PRD` to the Architect Agent to create a `TDD`.
3. Feeds the `TDD` to the Engineer Agent to generate implementation code and test suites.
4. Feeds the code to the QA Agent to execute the quality gate and output an audit report.

## Contributing
We welcome contributions! If you have ideas for improving the meta-prompt, adding support for new AI agents, or enhancing the documentation structure, please submit a pull request.

## License
This project is open-source and available under the [MIT License](LICENSE). You are free to use, modify, and distribute this framework in both open-source and proprietary codebases.

---
*Keywords: AI Prompt Engineering, Meta-Prompt, Cursor Prompts, Copilot Prompts, Claude Code Rules, Windsurf Rules, JetBrains AI, AI Coding Assistant, Software Architecture, Agentic Workflows, AI Software Delivery, ChatGPT Coding, LLM Development Framework, AI Engineering Pipeline, Automated Software Design, Context-Aware Prompts, System Architecture Prompting, Automated QA Audit, CI/CD AI Quality Gate, Programmatic Agent Chaining, Prompt Orchestration*