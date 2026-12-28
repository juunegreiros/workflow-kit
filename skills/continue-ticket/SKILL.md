---
name: continue-ticket
description: Picks up a ticket whose work stopped - reads its spec, answers, review files and log, and says what is done and what is left, in order. Use when the user says "continue <id>", "where were we on <id>" or "/continue-ticket".
argument-hint: <ticket id>
---

# Continue a ticket

## Input
The ticket id.

## Steps
1. Read, in the workflow folder: the spec (highest version) and its Status, the build report, `reviews/<id>/` (rounds, `issues.md`, `log.md`, fix reports).
2. Read the PR (state, head commit, CI) and the ticket in Linear.
3. Check the worktree: does it exist, is it clean, is it pushed.
4. Say where it stands in one sentence, then what is left as an ordered list, each item with the skill that does it (`/build`, `/review-pr`, `/post-review`, `/fix-pr`, `/close-ticket`).
5. Say what you found that disagrees (for example: the spec says In review but the PR is merged).

## Never
Never start the next step without being asked: this skill only reports.
