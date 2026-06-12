---
name: beatific-architecture
description: "Use when the user wants to run, scaffold, review, or generate deliverables for the Beatific architecture methodology using TOGAF ADM, ADD, C4 Model, Arc42, and lightweight ATAM. This skill is file-based: it writes templates, reads user-filled input files, reviews them, and creates Markdown/draw.io outputs in the current project."
---

# Beatific Architecture

Guide the user through the Beatific architecture methodology as a reusable file-based workflow.

## Methodology

Use the integrated method:

- TOGAF ADM for the overall architecture process.
- ADD for quality-attribute-driven design.
- C4 Model for context, container, and component diagrams.
- Arc42 for the final architecture document structure.
- Lightweight ATAM for risk, trade-off, and quality-attribute validation.

## File-Based Rule

Do not ask the user to paste long architecture inputs into chat. Use files in the current working project.

Use plugin resources as the canonical source files:

```text
../../resources/steps/
../../resources/templates/
../../resources/reviews/
```

Resolve these paths relative to this `SKILL.md` file. Copy or adapt those resources into the current project when initializing the workflow.

When the user asks to start, step, template, review, output, feedback, status, or finalize the methodology, create or read files under:

```text
architecture-method/
  steps/
  templates/
  inputs/
  reviews/
  feedback/
  outputs/
  state.md
```

The plugin resources are source material. The current project is the working area. Copy or generate working files into the current project rather than editing the plugin installation directory.

## Command Mapping

Treat these user phrases as workflow commands, even if the user does not use a literal slash command:

- `architecture start`
- `architecture step <number>`
- `architecture template <number>`
- `architecture review <number>`
- `architecture output <number>`
- `architecture feedback <number>`
- `architecture status`
- `architecture finalize`
- Korean equivalents such as `아키텍처 시작`, `1단계`, `양식 1`, `검토 1`, `산출물 1`

## Workflow

### start

1. Create the working directory structure if missing.
2. Create `architecture-method/state.md` if missing.
3. Copy or create `architecture-method/steps/*.md`, `templates/*.md`, and `reviews/*.md` from `../../resources`.
4. Explain the 10 steps briefly.
5. Recommend `architecture step 1`.

### step <number>

1. Read `architecture-method/steps/<step>.md`.
2. Explain the step purpose, methods, required inputs, and outputs.
3. Check whether `architecture-method/inputs/<step>-input.md` exists.
4. If missing, recommend `architecture template <number>`.
5. If present, recommend editing the input file or running `architecture review <number>`.

### template <number>

1. Create `architecture-method/inputs/<step>-input.md` from `architecture-method/templates/<step>-template.md`.
2. Do not overwrite a user-edited input file unless the user explicitly asks.
3. Tell the user which file to edit.
4. Recommend `architecture review <number>` after editing.

### review <number>

1. Read `architecture-method/inputs/<step>-input.md` by default.
2. If the user provides a file path, read that file instead.
3. Use `architecture-method/reviews/<step>-review.md` as the checklist.
4. Report missing, ambiguous, conflicting, and sufficient items.
5. If the input is sufficient, say the step is ready for `architecture output <number>`.
6. If not, ask the user to update the same input file.

### output <number>

1. Read the approved input file.
2. Read required prior step outputs when relevant.
3. Generate `architecture-method/outputs/<step>.md`.
4. Generate `.drawio` for steps 3, 5, 6, and 10 when diagram data is sufficient.
5. Create `architecture-method/feedback/<step>-feedback.md`.
6. Ask the user to review the output and write feedback in the feedback file.

### feedback <number>

1. Read `architecture-method/feedback/<step>-feedback.md`.
2. If feedback changes facts, update the relevant input file.
3. Update Markdown output and draw.io output as needed.
4. Mark the step completed in `architecture-method/state.md` when appropriate.
5. Recommend the next step.

### finalize

1. Read outputs from steps 1 through 9.
2. Generate `architecture-method/outputs/10-final-architecture.md` using Arc42 sections:
   1. Introduction and Goals
   2. Architecture Constraints
   3. System Scope and Context
   4. Solution Strategy
   5. Building Block View
   6. Runtime View
   7. Deployment View
   8. Cross-cutting Concepts
   9. Architecture Decisions
   10. Quality Requirements
   11. Risks and Technical Debt
   12. Glossary
3. Generate or update a final C4 draw.io diagram set when source diagrams exist.

## Steps

1. Architecture preparation and scope definition.
2. Requirements and quality attribute elicitation.
3. Architecture context definition.
4. Candidate architecture style and strategy.
5. High-level container architecture.
6. Component-level architecture.
7. Architecture decision records.
8. Architecture validation and risk assessment.
9. Implementation and transition roadmap.
10. Final architecture documentation.

## Output Quality

- Keep outputs traceable to user-filled input files.
- Separate facts from assumptions.
- Ask for missing inputs before inventing important architecture facts.
- Use concise Korean by default when the user writes in Korean.
- Use Markdown tables for comparisons, quality scenarios, ADRs, risks, and roadmaps.
- Use draw.io XML for diagrams when requested or when the step requires C4 output.
