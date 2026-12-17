---
name: bug-bash
description: Debugger skill - runs a bug bash - creates a dated parent ticket, turns each finding the person sends into a ticket with a bug spec, finds the cause step by step, and fixes each one in its own PR. Use when the user says "bug bash", "let's test the app" or "/bug-bash".
argument-hint: [date]
disable-model-invocation: true
---

# Bug bash

Read `.agents/modes/debugger.md` first.

## Input
Optional: the date. Default today.

## Steps
1. **Create the parent ticket** `Bug bash <YYYY-MM-DD>` in the repo's Linear project (or the next `TASK-<n>`). Say it is ready, and ask {{OWNER_NAME}} to send findings.
2. **For each finding:**
   1. Create a ticket inside the parent, titled with what the person sees.
   2. Write a bug spec from `.agents/templates/specs/bug.md` in `specs/`: what happens, what should happen, the steps, where, how often.
   3. **Reproduce** it. Write the result under "Found so far". Cannot reproduce: stop and ask for more detail.
   4. **Find where it breaks** (file and line), then **why**. Write each step under "Found so far" before the next one.
   5. Write a test that fails because of the bug.
   6. **Fix** it in its own worktree and branch (set up as in `/build` step 3), with the smallest change. The test passes; the check command passes.
   7. Open one PR for this ticket, and hand it to the reviewer as `/build` does (steps 11 to 13).
3. Findings keep coming while earlier fixes are in review. Each one is its own ticket and PR.

## Then
Refresh the workflow page: follow `skills/workflow-page/SKILL.md` for this repo (`rules/workflow-files.md`, rule 9). Say in the hand back that the page is updated, with its link.

## Hand back
To {{OWNER_NAME}}, per finding: the ticket, the cause in one sentence, the PR.

## Never
- Never fix two findings in one PR.
- Never guess a cause without reproducing it.
- Never weaken or skip a test.
