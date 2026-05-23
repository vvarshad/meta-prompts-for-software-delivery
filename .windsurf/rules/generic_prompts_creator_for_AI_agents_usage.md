---
description: Comprehensive usage guide and explanation of the thinking model behind the Generic Prompt Creator for AI Agents, outlining project documentation structure (global vs local docs) and multi-agent workflows.
globs: ["prompts/**/*", ".windsurf/rules/**/*"]
alwaysApply: false
---
# How To Use The Generic Prompt Creator For AI Agents

## Purpose

This document explains how to use [`generic_prompts_creator_for_AI_agents.md`](./generic_prompts_creator_for_AI_agents.md) and the thinking model behind it.

That file is a meta-prompt. Its job is not to build product code. Its job is to make an AI create a strong, project-specific prompt suite for a repository, based on the actual context of that project.

The goal is to avoid shallow prompt generation such as:

- one generic coding prompt for everything
- prompts that ignore the repo structure
- prompts that do not understand the architecture
- prompts that do not encode testing, security, or delivery rules

## What The Meta-Prompt Is Trying To Achieve

The generic prompt creator is designed to make an AI produce a prompt system that is:

- grounded in the real project
- role-based
- artifact-driven
- safe for serious software delivery
- understandable by both humans and AI agents

It assumes that effective AI delivery usually needs more than one prompt.

Instead of asking an AI:

- “make me prompts for my project”

the meta-prompt tells the AI to:

1. inspect the repository first
2. understand the project’s operating model
3. decide which prompt roles are actually needed
4. create those prompts with explicit responsibilities
5. create a README/playbook so humans know how to use them

## When To Use It

Use the meta-prompt when:

- starting a new project and you want a prompt system from day one
- adopting AI-assisted development in an existing codebase
- replacing weak or inconsistent prompt files
- standardizing how AI agents collaborate with a human owner
- building a repeatable AI delivery workflow across projects

It is most useful for projects that have:

- multiple layers such as backend, frontend, infra, or data
- meaningful architecture constraints
- testing and release discipline
- security, privacy, or compliance concerns
- feature specs and design docs as part of delivery

It is less necessary for:

- tiny throwaway prototypes
- very small scripts
- one-off experiments where formal handoffs are unnecessary

## What Inputs You Should Give The AI

The meta-prompt becomes much more effective when the AI can inspect real project context.

You should provide or point it to:

### 1. Mission and vision documents

Examples:

- `VISION_MISSION.md`
- project charter
- product brief
- README with product purpose

This tells the AI what the product is trying to be.

### 2. Architecture and technical constraints

Examples:

- `AGENTS.md`
- stack conventions
- repository rules
- architecture docs
- security docs

This tells the AI what it must not violate.

### 3. Existing docs and trackers

Examples:

- vision or mission docs
- feature tracker
- architecture docs
- API contract or interface docs
- frontend docs
- security docs
- data model or ERD docs
- deployment or runtime topology docs
- testing strategy docs
- integration catalog or provider docs
- compliance or privacy docs
- release docs

This tells the AI how the project already organizes decisions and artifacts.

### 4. Repository structure

The AI should be able to inspect:

- source folders
- test folders
- infra/config folders
- docs folders

This tells the AI how prompts should route outputs and what specialist roles may be needed.

### 5. Optional domain-specific context

Examples:

- financial rules
- healthcare privacy constraints
- data platform workflow
- hardware integration requirements
- legal or reporting rules

This helps the AI decide whether specialist prompts are required.

## Recommended Documentation Structure For A Project

The generic prompt creator is strongest when the repository has a clear documentation architecture.

The AI does not need every project to have every possible document, but it should inspect the project and decide which documents should exist globally and which should stay local to features or modules.

### 1. Global or master documents

These are cross-project documents that many prompts should read and some prompts may update.

At minimum, most serious software projects should consider:

- vision, mission, or product charter
  - defines what the product is trying to be
- master feature tracker or roadmap
  - defines the globally tracked backlog, feature states, and delivery priorities
- master system architecture document
  - defines the core architecture, domain model, module boundaries, and system rules
- master API contract or interface standards document
  - defines service contracts, DTO/API expectations, interface standards, and compatibility rules when relevant
- master frontend architecture document
  - defines the frontend interaction model, state ownership, route model, and UI architecture when relevant
- master security architecture document
  - defines trust boundaries, authn/authz model, data protection, and security controls

Highly recommended global documents for many non-trivial projects:

- master data model or ERD document
  - defines global entities, relationships, authoritative data concepts, and persistence shape
- master deployment or runtime topology document
  - defines infrastructure shape, runtime zones, deployment boundaries, and environment topology
- master testing or quality strategy document
  - defines test layers, validation expectations, and quality gates
- master integration catalog or integration architecture document
  - defines external systems, provider trust models, contracts, and ingestion patterns
- master compliance, privacy, or governance document
  - defines retention, consent, reporting, privacy, or legal constraints when relevant
- glossary or domain language document
  - defines business terms so prompts and humans use the same vocabulary
- AI delivery methodology or engineering workflow document
  - defines how AI agents collaborate with humans, artifacts, and review gates

Optional global documents depending on project maturity and domain:

- ADR index or architecture decision record catalog
- observability and incident-response document
- release management or operational readiness document
- coding standards or engineering conventions document if not already represented elsewhere

### 2. Local or feature-level documents

These are documents created for a specific feature, module, service, or release.

Common local documents include:

- feature spec or PRD
- feature design document
- feature test strategy or verification notes when the project benefits from explicit per-feature validation
- API change notes or contract deltas when a feature changes published interfaces materially
- data migration notes when a feature changes persistence meaningfully
- rollout or operational notes when release risk is material
- integration notes when a feature changes provider behavior
- privacy or security review notes when a feature is sensitive
- local ADRs when the project records feature-level design decisions

### 3. Why this structure matters

Without a global versus local split, prompt suites often become weak because:

- prompts do not know which files are authoritative
- feature docs start duplicating system rules
- implementation prompts update the wrong artifacts
- master architecture drift is not detected
- release and review decisions become conversational instead of document-backed

The meta-prompt should therefore generate prompts that explicitly state:

- what master documents they must read first
- what local documents they are expected to create or update
- when they should propose a master-document update instead of silently changing only a local design

### 4. Prompt-to-document ownership pattern

A good generated prompt suite usually follows this pattern:

- master prompts own global architecture and policy documents
- product prompts own feature specs
- design prompts own feature design docs
- implementer prompts own code, tests, and minimal accuracy-preserving documentation updates
- specialist prompts own domain-specific validation or augmentation
- independent review prompts own readiness findings and release recommendation

The exact names vary by project, but the ownership separation is important.

## The Expected Thought Process Behind The Meta-Prompt

The thinking model is:

`Inspect -> Infer project operating needs -> Design prompt roles -> Define artifacts and gates -> Document usage`

More explicitly:

### Step 1: Understand the project first

The AI should not generate prompts from assumptions.

It should inspect:

- what the product does
- how risky the domain is
- what technologies are used
- what documents already exist
- how work is expected to flow

This prevents generic prompt spam.

### Step 2: Decide what roles are needed

Not every project needs the same prompt suite.

For example:

- a frontend-only project may not need a DBA prompt
- a regulated data product may need compliance and privacy prompts
- an integration-heavy system may need a provider-ingestion prompt
- a small internal service may only need spec, design, implement, and QA prompts

The meta-prompt forces the AI to decide this from context rather than generating every possible role blindly.

### Step 3: Separate responsibilities

Good prompt suites split responsibilities such as:

- product/spec creation
- architecture/design
- implementation
- specialist depth
- independent review

This matters because one “do everything” prompt usually causes:

- muddled outputs
- skipped design thinking
- weak handoffs
- poor review discipline

### Step 4: Encode project truth into the prompts

The most important part of the methodology is that prompts must explicitly inherit project truth.

That means each prompt should state:

- what files to read first
- what rules are binding
- what artifacts it must produce
- when it must stop instead of guessing
- what completion means

This is what makes the prompt suite useful for a real project.

That project truth should also include the documentation map:

- which master docs are authoritative
- which feature docs are local
- which prompts own them
- when a prompt must escalate from local documentation to master-document updates

### Step 5: Create a playbook, not just prompts

Even strong prompts are harder to use if humans do not know:

- which one to run first
- when specialist prompts are needed
- what the default delivery flow is

That is why the meta-prompt requires a `prompts/README.md`.

The README turns the prompt set into an operating system rather than a loose pile of files.

### Step 6: Make the documentation architecture explicit

The prompt suite is much stronger when the AI also defines:

- the recommended global document set
- the recommended local document set
- which prompts should read them
- which prompts should update them

This prevents the prompt suite from becoming operationally ambiguous.

## How To Actually Use It

### Recommended usage pattern

1. Open the target repository.
2. Make sure the AI can read the important project files.
3. If using an AI editor like Cursor, Windsurf, or Claude Code, it will automatically detect [`generic_prompts_creator_for_AI_agents.md`](./generic_prompts_creator_for_AI_agents.md). Otherwise, give the AI the contents of the rule.
4. Tell it to inspect the repository and create or improve the `prompts/` folder.
5. Review the generated prompt files and README.
6. Refine any project-specific naming, artifacts, or specialist roles as needed.

### Example usage instruction

You can pair the meta-prompt with a short instruction like:

```md
Use the repository context to create a project-specific prompt suite under `prompts/`.
Review any existing prompts before replacing them.
Tailor the prompts to this project’s architecture, testing, security, and documentation rules.
Also create `prompts/README.md` with a Mermaid flow diagram showing how to use the prompts.
```

## Generic Example Prompt Flow

Below is a generic example of how a generated prompt suite is typically used.

The exact prompt names will vary by project, but the flow usually looks like this:

```mermaid
flowchart TD
    A[Human defines product idea or change request] --> B{Do master project rules or architecture need to be created or updated?}

    B -->|Yes| C[Run master architecture prompt]
    B -->|Yes| D[Run master frontend prompt if applicable]
    B -->|Yes| E[Run master security prompt if applicable]
    B -->|No or after updates| F[Run product or requirements prompt]

    C --> F
    D --> F
    E --> F

    F --> G[Create feature spec artifact]
    G --> H[Run feature design prompt]
    H --> I[Create feature design artifact]

    I --> J{Are specialist prompts needed?}
    J -->|Database, migration, or data integrity risk| K[Run DBA or data-integrity prompt]
    J -->|Infrastructure, runtime, CI/CD, or observability impact| L[Run platform or DevOps prompt]
    J -->|Compliance, privacy, or jurisdiction concerns| M[Run compliance or privacy prompt]
    J -->|External providers, feeds, imports, or webhooks| N[Run provider or integration prompt]
    J -->|No| O[Run implementer prompt]

    K --> O
    L --> O
    M --> O
    N --> O

    O --> P[Implement code, tests, and required docs]
    P --> Q[Run independent QA or release-readiness prompt]
    Q --> R{Ready?}

    R -->|Yes| S[Accept implementation and update trackers]
    R -->|No| T[Return to implementer and relevant specialist prompts]
    T --> O
```

### How to read this diagram

- Master prompts define or repair project-wide rules.
- Requirements prompts define what a feature must do.
- Design prompts define how the feature should work.
- Specialist prompts are optional branches, not manual steps.
- The implementer prompt should work from approved artifacts, not from raw conversation alone.
- An independent review prompt should verify completion before the work is treated as done.

### Generic example sequence

For a normal software feature, a generated prompt suite will usually be used like this:

1. Run the requirements prompt to produce a feature spec.
2. Run the design prompt to produce a feature design.
3. Run any specialist prompt only if the feature crosses that boundary.
4. Run the implementer prompt to write code and tests.
5. Run the review or QA prompt to verify readiness.

For a foundational architecture reset, the sequence usually starts with one or more master prompts before feature-level work begins.

## How The Generated Prompts Should Interact With Documentation

The generated prompts should usually follow this documentation interaction pattern:

### Master prompts

They should:

- read the broadest project truth documents first
- create or update system-wide architecture and policy documents
- avoid writing feature-local implementation details

### Product or requirements prompts

They should:

- read the vision, tracker, and master rules
- create feature-local spec artifacts
- update the master tracker only when necessary for naming or portfolio clarity

### Design prompts

They should:

- read master architecture and master policy documents
- create feature-local design artifacts
- recommend master-document changes when feature work exposes systemic gaps

### Implementer prompts

They should:

- read the spec, design, and relevant master docs
- update code, tests, and minimal implementation-truth documentation
- update trackers only after actual completion

### Specialist prompts

They should:

- read both the feature artifacts and the relevant master docs in their domain
- deepen design and implementation where their risk area is involved
- recommend updates to global docs if the project’s permanent rules have changed

### Independent review prompts

They should:

- treat the documents as the verification baseline
- check whether implementation, tests, and tracker state match the approved artifacts

## What Good Output Looks Like

A good result from the meta-prompt will usually include:

- clearly named prompt files
- a default feature lifecycle prompt chain
- optional specialist prompts only where justified
- strong references to real project files
- an explicit documentation model covering global and local artifacts
- explicit non-negotiable constraints
- output expectations and halting rules
- a README explaining the flow

Signs the output is weak:

- prompts are generic and interchangeable
- no reference to actual project files
- no distinction between design and implementation
- no distinction between master documents and feature-local documents
- no testing or security requirements
- no README or workflow explanation
- too many unnecessary specialist prompts

## Why This Works Better Than A Single Prompt

For serious software projects, one all-purpose prompt is usually not enough.

Different stages of work need different behavior:

- product thinking
- design thinking
- implementation discipline
- database or infra depth
- release verification

The meta-prompt is built around that reality.

It does not assume that better wording alone solves the problem. It assumes that effective AI collaboration requires:

- role separation
- artifact discipline
- context grounding
- review gates
- documentation ownership and artifact clarity

## Recommended Human Review After Generation

After the AI creates the prompt suite, a human should still review:

1. whether the prompt roles match the real project
2. whether any prompt is over-engineered
3. whether important constraints are missing
4. whether the documentation structure is explicit and sensible
5. whether the README reflects the desired workflow
6. whether any domain-specific specialist role should be added or removed

## Final Advice

Use the meta-prompt as a prompt-system generator, not as a one-time text generator.

Its real value is that it helps an AI create:

- a reusable delivery workflow
- a project-specific operating model
- a safer collaboration pattern between humans and AI agents
- a documentation architecture that prompts can actually operate against

If the project changes materially, run the meta-prompt again against the updated repository context and ask the AI to review and evolve the existing prompt suite rather than recreating it blindly.

## The Rule Enforcement Feedback Loop

An AI agent's execution is only as reliable as the feedback loop that enforces its rules. When developers use an AI-assisted software delivery framework, they will occasionally run into cases where an AI agent makes a mistake, misses a constraint, or generates suboptimal code. Rather than manually fixing the error and moving on, the framework relies on a self-correcting prompt cycle:

```mermaid
flowchart LR
    A[AI Agent Mistake / Defect] --> B[Identify Missing Constraint]
    B --> C[Update AGENTS.md / VISION_MISSION.md]
    C --> D[Run Meta-Prompt to Regenerate Prompts]
    D --> E[Enforce Updated Rules in Next Runs]
```

### Steps of the Feedback Loop:
1. **Capture Recurring Mistakes**: Note any code patterns, missing tests, or security lapses the AI agent repeatedly produces.
2. **Update the Source of Truth (`AGENTS.md`)**: Translate the fix into a concrete rule and add it under the appropriate section of `AGENTS.md` (e.g., under Coding Rules, Security, or Testing).
3. **Regenerate the Prompt Suite**: Run the generic prompts creator (meta-prompt) again, instructing the LLM to inspect the updated `AGENTS.md` and regenerate the prompt files.
4. **Deploy Rules to IDE Editor Context**: Run `./init.sh` to sync the updated rules to your IDE configs (`.cursor/`, `.claude/`, `.windsurf/`, or `.github/copilot-instructions.md`) to guarantee that all downstream LLM agent executions immediately adhere to the newly established constraints.

