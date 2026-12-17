---
name: plan
description: Planner skill - models and documents a new feature with the person, divides it into a parent ticket and workable tickets as an action list, and after approval creates the tickets and one approved spec per ticket. Use when the user says "plan <feature>", "let's plan" or "/plan".
argument-hint: <the idea, or a plan spec id>
disable-model-invocation: true
---

# Plan a feature

Read `.agents/modes/planner.md` first.

## Input
The idea in plain words, or the id of a plan spec (`.agents/templates/specs/plan.md`) in the workflow folder.

## Reads
- The repo's `AGENTS.md` (profile) and the rules it imports.
- The code areas, docs and tickets the idea touches. Read before proposing.
- Existing Linear tickets of the project, to avoid duplicates.

## Steps
1. **Understand.** Restate the idea in two sentences. Ask what is unclear, one question at a time.
   - **{{OWNER_NAME}} already named the tickets and their ids** (for example `task-2`: style library, `task-3`: tests): no parent and no plan answer. Skip steps 2 to 6 and 8. Write one spec per ticket as step 7 says, but with Status `Draft`, "Approved by" empty, and a "Decisions" table (the choice, the options, your recommendation). Do step 9. Stop for {{OWNER_NAME}}: show the specs. After the approval, set each one to `Approved`, with the name and date. With Linear, only use ids of tickets that exist.
2. **Model.** Write the assumptions, the data model, the API contract (when there is an API), the business rules and the architecture (`rules/code-design.md`, R11 to R14), the things the feature works with, their fields and how they relate, what exists already in the code (file and line), and where the code will live: one file per concern, grouped in a folder per feature (`rules/code-design.md`, R8). Use `.agents/templates/results/plan.md`, Status `Modeling`. Save it as `<parent id> - <feature> - plan.md` in the workflow folder's `specs/`. The parent id is the next `TASK-<n>` (`rules/workflow-files.md`, rule 4). With Linear, rename it once to the Linear parent id in step 6. Edit it in place until it is approved.
3. **Stop for {{OWNER_NAME}}:** show the model. Change it until {{OWNER_NAME}} agrees.
4. **Divide.** One parent ticket (by meaning), then the tickets (workable slices). Each ticket says what a person can do after it, what blocks it, and its size. Keep them small: one PR each. Write the work mode in the plan: `One PR per ticket` (the default), or `Feature branch` when {{OWNER_NAME}} asks for it (`rules/git-safety.md`, rule 1): one branch and one PR for the whole feature, one commit per ticket. Add the parallel work, the acceptance criteria, the test scenarios, and every unresolved decision, with options and a recommendation. Status `Action list waiting for approval`.
5. **Stop for {{OWNER_NAME}}:** show the action list. Change it until {{OWNER_NAME}} approves. Write "Approved by" and the date.
6. **Create the tickets.**
   - **With Linear:** the parent, then each ticket inside it, with the blocking relations, in {{OWNER_NAME}}'s voice (`rules/authorship.md`).
   - **Without Linear:** nothing to create. The parent is the plan answer; each ticket gets the next `TASK-<n>` and is its spec file (step 7). The action list in the plan answer is the ticket list and holds what blocks what.
7. **Write one spec per ticket** from `.agents/templates/specs/default.md`, Agent `Builder`, Status `Approved`, "Approved by" copied from the action list. Fill "What exists already" with what you found, and "Files" with each file the ticket creates or changes and its one responsibility. Save each in `specs/`.
8. Set the plan's Status to `Tickets created`, with the ticket links or spec paths.
9. **Check the kit is on the base branch:** `.agents/` exists on `<remote>/<base_branch>` (`rules/git-safety.md`). Without a clone, ask GitHub: `gh api repos/<owner>/<repo>/contents/.agents?ref=<base_branch>` (the repo must be attached to the session). Also compare `.agents/KIT_VERSION` with the kit's version: older means `/kit-sync` is the first blocker, before any builder starts, unless every newer version in the kit's `CHANGELOG.md` says `Sync: not needed`. If `.agents/` is missing but the setup PR is open, read the kit from that PR's branch, and make the setup ticket the blocker of every ticket: builders start on top of its branch (a stack). The setup is local only (a setup spec that says `Local only, not pushed`): read the kit from that branch on this computer, and say that the branch must be pushed before a ticket can open a PR. No setup at all: `/kit-setup` is the blocker.

## Then
Refresh the workflow page: follow `skills/workflow-page/SKILL.md` for this repo (`rules/workflow-files.md`, rule 9). Say in the hand back that the page is updated, with its link.

## Hand back
To {{OWNER_NAME}} and the coordinator: the parent ticket, the tickets, which are unblocked now, and the spec paths.

## Never
- Never create a ticket before the action list is approved. Draft specs for tickets {{OWNER_NAME}} named are allowed.
- Never write code or open a branch.
