# Contributing to the Meta-Prompt Framework

First off, thank you for considering contributing to this repository! It's people like you that make open-source frameworks robust and universally useful.

This document outlines the process for contributing to the `meta-prompts-for-software-delivery` project.

## 🧠 Philosophy

Our goal is to build the highest-quality, most disciplined meta-prompt for AI software delivery. We value:
1. **Context over Boilerplate:** Prompts must enforce project-specific constraints rather than generic advice.
2. **Discipline over Speed:** AI agents should be taught to verify, test, and design before implementing code.
3. **Simplicity:** The meta-prompt (`generic_prompts_creator_for_AI_agents.md`) should remain a single, easily copy-pasteable file.

## 🛠️ How You Can Contribute

There are several ways to contribute to this project:

### 1. Enhancing the Core Meta-Prompt
If you've found a way to make `generic_prompts_creator_for_AI_agents.md` produce better, more structured, or more reliable output across different LLMs (like GPT-4, Claude 3.5 Sonnet, etc.), we want to see it!
* Keep edits concise.
* Ensure the tone remains authoritative ("Principal AI Workflow Architect").

### 2. Adding Specialist Roles to the Examples
Have you successfully generated a great prompt for a `DevOps-Agent`, a `DBA-Agent`, or a `Security-Auditor-Agent`? 
* Add it to the corresponding product's `prompts/` directory under `examples/` (e.g., `examples/fincore_financial_platform/prompts/`).
* Ensure it follows the same rigorous structure (Mandatory Context, Responsibilities, Non-Negotiable Constraints) as the other examples.

### 3. Improving Repository Templates and Examples
If you have a better way to structure `VISION_MISSION.md` or `AGENTS.md` (e.g., adding templates for different tech stacks like Python/FastAPI or Go/gRPC):
* Submit improvements to the generic templates under `templates/`.
* Alternatively, add a new example product directory under `examples/` (e.g., `examples/your_new_app/`) containing your `VISION_MISSION.md`, `AGENTS.md`, and the generated `prompts/` folder.

### 4. Fixing Typos and Documentation
Documentation is a first-class citizen here. If you spot a typo in the `README.md` or `usage.md`, or if you can improve the explanations, your PR is welcome!

## 🚀 Pull Request Process

1. **Fork the repo** and create your branch from `main`.
2. **Make your changes.** If you are modifying the core meta-prompt, please test it first in an IDE (like Cursor) or a standard LLM chat to ensure it doesn't degrade the generated output.
3. **Update documentation** if your change adds new concepts or files.
4. **Submit a Pull Request** using the provided PR template. Ensure your PR description clearly states *why* the change is necessary and *what* it improves.

## 🐞 Reporting Bugs or Hallucinations

If the meta-prompt causes an LLM to consistently hallucinate or fail to generate the `prompts/` folder correctly, please open an issue!

Provide:
* The LLM you were using (e.g., GPT-4o, Claude 3.5 Sonnet).
* The IDE/Tool (e.g., Cursor, GitHub Copilot).
* The context you provided (e.g., what was in your `AGENTS.md`).
* The unexpected output.

## 💬 Discussions

If you aren't sure if a feature belongs in the core meta-prompt or just want to share how you are using it in your team, open a **Discussion** on GitHub! We'd love to hear your use cases.

Thank you for helping us build better AI operating systems!