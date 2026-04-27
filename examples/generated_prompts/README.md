# Generated AI Prompt Suite (Example)

This directory contains examples of what the meta-prompt (`generic_prompts_creator_for_AI_agents.md`) generates when run against a repository. The generated files form an "AI operating system" designed specifically for that project's architecture, stack, and rules.

## The Flow
The AI typically generates a README along with a set of prompts. The README explains the project's documentation structure and the flow of how to use the prompts.

For example, a typical flow might be:
1. Run the product/spec prompt (`01-PM-Agent-requirements-prompt.md`) to define the feature.
2. Run the design prompt (`02-Architect-Agent-design-prompt.md`) to define how it should be built.
3. Run specialist prompts (e.g., DBA) if the feature crosses domain boundaries.
4. Run the implementer prompt (`03-Expert-Engineer-Agent-implementer-prompt.md`) to write the code and tests based on the approved artifacts.

The exact prompts generated depend entirely on the context of the repository the meta-prompt is run against.
