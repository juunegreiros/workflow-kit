# {{ID}} - {{TITLE}}

**Agent:** {{Planner | Builder | Reviewer | Designer | Debugger}}
**Repo:** {{REPO}} · **Ticket:** {{LINK or "None"}} · **PR:** {{LINK or "None"}}
**Status:** {{Draft | Approved | Building | In review | Merged | Closed}}
**Version:** {{v1}} · **Date:** {{DATE}} · **Approved by:** {{empty until approved}}
**Blocked by:** {{tickets, or "None"}}

## Context you need before reading
- **{{term}}**: {{one line}}

## Goal
{{What is true when this is done. For a feature: what a person sees or can do.}}

## Why
{{Two or three sentences.}}

## Scope
- {{in}}

## Out of scope
- {{not in, even if it looks related}}

## Read first
- `.agents/modes/{{agent}}.md`, `AGENTS.md` and the rules it lists
- {{files, docs, tickets, PRs, designs, with file and line}}

## What exists already
{{Code or patterns to reuse, with file and line. "None found" if searched.}}

## Files
{{Each file to create or change, grouped by folder, with its one responsibility (`rules/code-design.md`, R8). For example `lib/<feature>/types.ts`: the item and status types. When the ticket adds fixed values (statuses, limits, labels), list the constants file too, for example `lib/<feature>/constants.ts` (R10).}}

## Steps
1. {{in order}}

## Done when
- [ ] {{checkable}}

## Hand back
- **Answer:** {{template, and where it goes}}
- **Tell:** {{{{OWNER_NAME}} | coordinator | reviewer | builder}}

## Ask {{OWNER_NAME}} before
- {{anything beyond ask-first.md}}
