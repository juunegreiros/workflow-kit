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
The user approves twice: the model (step 3) and the list of tickets (step 5).

1. **Understand.** Say the idea back in two sentences. Ask what is unclear, one question at a time.
   The user gave a list of tickets instead of an idea: follow "When the tickets already exist" below.
2. **Model.** Copy `.agents/templates/results/plan.md` to the workflow folder's `specs/`, named `<parent id> - <feature> - plan.md`, with Status `Modeling`. The parent id is the next `<id_prefix>-<n>` (`rules/workflow-files.md`, rule 4). Fill these sections:
   - **Assumptions:** what you take as true without asking.
   - **Data model:** the things the feature works with, their fields, and how they relate.
   - **API contract,** when there is an API.
   - **Business rules.**
   - **Architecture:** the layers (`rules/code-design.md`, R11 to R14).
   - **What exists already** in the code, with file and line.
   - **Where the code lives:** one file per concern, in a folder per feature (`rules/code-design.md`, R8).
3. **Stop: the user approves the model.** Show it, and change it in the same file until the user agrees.
4. **Divide the work into tickets.** Fill the rest of the plan:
   - **Parent ticket:** the whole feature.
   - **Tickets:** small slices, one PR each. For each one: what a person can do after it, what blocks it, and its size.
   - **Work mode:** `One PR per ticket` (the default), or `Feature branch` when the user asks for it: one branch and one PR for the whole feature, one commit per ticket (`rules/git-safety.md`, rule 1).
   - **Parallel work, acceptance criteria and test scenarios.**
   - **Unresolved decisions:** each one with its options and your recommendation.

   Set the Status to `Action list waiting for approval`.
5. **Stop: the user approves the list of tickets.** Show it, and change it until the user agrees. Then set the Status to `Approved`.
6. **Create the tickets.**
   - **With Linear:** create the parent, then each ticket inside it, with what blocks what. Write them in the user's voice (`rules/authorship.md`). Rename the plan file to the parent's Linear id.
   - **Without Linear:** there is nothing to create. The plan is the parent ticket, and each spec of step 7 is a ticket with the next `<id_prefix>-<n>`.
7. **Write one spec per ticket** from `.agents/templates/specs/default.md`, in `specs/`: Agent `Builder`, Status `Approved`, because approving the list approves the specs. Fill "What exists already" with what you found, and "Files" with each file the ticket creates or changes and its one responsibility.
8. **Finish the plan file:** Status `Tickets created`, with the link or the spec path of each ticket.

## When the tickets already exist
Sometimes the user does not bring an idea to divide, but tickets that are already defined. Example: "Write the specs for `ABC-2`, the style library, and `ABC-3`, the tests." There is nothing to model or divide, so there is no plan file and no parent ticket.

1. With Linear, check that each ticket exists. Never invent an id.
2. Write one spec per ticket, as step 7 says, but with Status `Draft`. Add a "Decisions" table: each open choice, its options and your recommendation.
3. **Stop: the user approves the specs.** Then set each Status to `Approved`.

## Then
Refresh the workflow page: follow `skills/workflow-page/SKILL.md` for this repo (`rules/workflow-files.md`, rule 9). Say in the hand back that the page is updated, with its link.

## Hand back
To the user and the coordinator: the parent ticket, the tickets, which are unblocked now, and the spec paths.

## Never
- Never create a ticket before the action list is approved. The one exception is "When the tickets already exist": there you write Draft specs.
- Never write code or open a branch.
