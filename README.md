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

## Quick Start: Generate Your Custom AI Prompt Suite

Follow these 3 simple steps to bootstrap your project's AI operating system:

1. **Copy the Meta-Prompt:** 
   Open [`generic_prompts_creator_for_AI_agents.md`](generic_prompts_creator_for_AI_agents.md) and copy its entire content.

2. **Provide Context in Your IDE:** 
   Open your AI assistant chat (e.g., Cursor, JetBrains AI, GitHub Copilot) within your project's workspace. Ensure the AI has context of your repository. (Pro-tip: Create files like `VISION_MISSION.md` or `AGENTS.md` to feed it your architectural rules—see the `examples/repo_templates` directory).

3. **Run the Meta-Prompt:** 
   Paste the copied meta-prompt into the AI chat and execute it. 
   
   **The AI will analyze your project and generate a custom `prompts/` folder containing role-specific Markdown files tailored to your repository!**

## Example Workflow (What You Get)

Once you run the meta-prompt, the AI will generate a structured directory of prompts (see the [`examples/generated_prompts`](examples/generated_prompts/) folder for real enterprise-grade examples). 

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

## Deep Dive & Usage Guide
For a comprehensive understanding of how this framework works, why it's necessary for serious software delivery, and how to structure your project to get the best results, read the **[Comprehensive Usage Guide](generic_prompts_creator_for_AI_agents_usage.md)**.

## What's Included in This Repository
- 📄 `generic_prompts_creator_for_AI_agents.md`: The core meta-prompt.
- 📘 `generic_prompts_creator_for_AI_agents_usage.md`: The detailed usage guide and philosophy.
- 📂 `examples/`: 
  - `repo_templates/`: Examples of how to prime your repository (e.g., `VISION_MISSION.md`, `AGENTS.md`) before running the meta-prompt.
  - `generated_prompts/`: A mock output folder showing what the meta-prompt actually generates for a strict, enterprise-grade project.

## Contributing
We welcome contributions! If you have ideas for improving the meta-prompt, adding support for new AI agents, or enhancing the documentation structure, please submit a pull request.

## License
This project is open-source and available under the [MIT License](LICENSE). You are free to use, modify, and distribute this framework in both open-source and proprietary codebases.

---
*Keywords: AI Prompt Engineering, Meta-Prompt, Cursor Prompts, Copilot Prompts, JetBrains AI, AI Coding Assistant, Software Architecture, Agentic Workflows, AI Software Delivery, ChatGPT Coding, LLM Development Framework, AI Engineering Pipeline, Automated Software Design, Context-Aware Prompts, System Architecture Prompting*