# Plan {{ID}} - {{FEATURE}} (v{{n}})

**Status:** {{Modeling | Action list waiting for approval | Approved | Tickets created}}
**Date:** {{DATE}} · **Approved by:** {{empty until approved}}
**Work mode:** {{One PR per ticket | Feature branch}}

## Context you need before reading
- **{{term}}**: {{one line}}

## The feature in plain English
{{What a person can do when it is done.}}

## Assumptions
{{What you take as true without asking, one per line. {{OWNER_NAME}} confirms or corrects them.}}

## Data model
{{The things the feature works with (for example: product, cart, cart item), their fields with type and limits, and how they relate. Where the data lives (`rules/code-design.md`, R11). A small diagram when it helps.}}

## API contract
{{Only when the feature has an API. One row per route (`rules/stack/api-routes.md`).}}
| Method | Path | Body | Success | Errors |
|---|---|---|---|---|
| {{POST}} | {{/api/<items>}} | {{`{ <field> }`}} | {{201, the new item}} | {{400 validation, 500}} |

## Business rules
{{Numbered BR1, BR2… Each says the rule, where it is enforced (service, schema, both), and the error a person sees when it is broken.}}

## Architecture
{{The layers and where each part lives (R12, R13): route, service, repository; presentation, UI state, server state. Only what this feature needs (R14).}}

## Where the code lives
{{The folders and files the feature will have, one concern per file (`rules/code-design.md`, R8, R10), and which ticket creates each. Each constant goes in the file of the first ticket that uses it. List the exact texts people see (errors, labels, empty states). The first ticket with a screen adds the page's `<h1>`, so headings start at level 1. Each shared file or helper (types, constants, validation, body parsing) is made by one ticket, and the tickets that need it are blocked by it; or the plan writes the file's full content so every builder copies it exactly. A form says when its errors show.}}

## What exists already
{{Code, screens, tickets to build on, with file and line.}}

## Parent ticket (macro)
**{{Title}}:** {{what it delivers, by meaning}}

## Tickets (micro): the action list
| # | Ticket | What a person can do after it | Blocked by | Size |
|---|---|---|---|---|
| 1 | {{title}} | {{one line}} | {{None | #n}} | {{S | M | L}} |

## What blocks what
{{A short diagram, or "None".}}

## Parallel work
{{Which tickets can be built at the same time, and which shared files must exist first.}}

## Acceptance criteria
{{Checkable lines, grouped by ticket. Each one is something a person or a request can do and see.}}

## Test scenarios
{{One line per scenario: what is tested, the level (unit, route, component), and the rule or criterion it protects. Business rules, API validation and critical interactions first (`rules/testing.md`, rule 0).}}

## Unresolved decisions
{{Each open choice that changes what is built: the options, your recommendation, and who decides. Never decide silently.}}

## Out of scope
- {{not in this feature}}

## Decisions
{{Each choice, and why.}}

## Questions for {{OWNER_NAME}}
{{One per line. Mark an answered question with its answer and the time, and keep it in the list. A question that no longer matters is struck through, with why.}}

## Status
- **Done:**
- **Not done:**
- **What you must do:**
