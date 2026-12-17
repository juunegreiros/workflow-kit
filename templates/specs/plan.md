# Plan {{ID}} - {{FEATURE}}

**Agent:** Planner
**Repo:** {{REPO}} · **Linear project:** {{LINK or "None"}} · **Date:** {{DATE}}

## Context
{{What {{OWNER_NAME}} wants to build and for whom, in {{OWNER_NAME}}'s words.}}

## Architecture
{{Only the choices for this feature that the kit's rules leave open, for example the data library, where the data lives, optimistic updates. The rules already cover the layers, validation, response shapes and tests (`rules/code-design.md` R11 to R14, `rules/stack/`).}}

## Requirements
{{What a person can do, one per line, with exact limits and defaults (for example: a name has {{min}} to {{max}} characters after trimming; a new item starts in {{default state}}).}}

## Restrictions
{{Size (for example a 60-minute prototype), what is not needed (database, login), what must not change.}}

## Expected result
The plan answer (`results/plan.md`), with every section filled: assumptions, data model, API contract, business rules, architecture, tickets, what blocks what, parallel work, acceptance criteria, test scenarios, unresolved decisions. No code and no tickets before {{OWNER_NAME}} approves it.

## Read first
- `.agents/modes/planner.md`, `AGENTS.md`
- {{the code areas, docs and tickets to start from}}

## Hand back
- **Answer:** the plan answer (`results/plan.md`)
- **Tell:** {{OWNER_NAME}}, after the model; again after the action list
