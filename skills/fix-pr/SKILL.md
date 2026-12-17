---
name: fix-pr
description: Builder skill - fixes the review comments the reviewer handed over, on the same branch, runs the checks, pushes one fix commit, writes the fix report and asks the reviewer for a re-review. Use when the reviewer or the user says "fix the comments", "fix <id>" or "/fix-pr".
argument-hint: <ticket id>
disable-model-invocation: true
---

# Fix the review comments

Read `.agents/modes/builder.md` first.

## Input
The ticket id. The list to fix is the reviewer's handoff message and `reviews/<id>/issues.md` (Decision `fix in this pr`, State `fixing comments`).

## Steps
1. **Build the checklist:** one item per issue to fix. Leave out the issues marked not to fix.
2. **Check the PR** is open. Merged or closed: stop.
3. **Go to the ticket's worktree** in this session's clone (create it on the existing branch if it is gone, install dependencies, set the git author: `rules/git-safety.md`). It must be clean; pull the branch.
4. **Fix each item** with the smallest change. Stay in scope. An item that needs a decision the handoff does not give: ask one question, and go on with the others.
5. **Conflicts with the base branch:** merge it, keep the work of both sides; ask when both sides change the same logic differently.
6. **Run the check command.** It must pass.
7. **Commit** one fix commit (files by name, `commit_format`, saying what changed, not "fix comments"). Push. Never force-push. When the fix changes what the PR does or its tests, update the PR description (`.agents/templates/results/pr-description.md`).
8. **Write the fix report** from `.agents/templates/results/default.md` in `reviews/<id>/` as `fix-v<n>.md`: one row per item (id, what changed, file and line), the checks, what was not fixed and why. In `issues.md`, set State `re-reviewing` for each item you fixed.
9. **Ask for a re-review:** message the reviewer thread with the PR, the new commit, one line per item fixed, and the check result.

## Then
Don't refresh the workflow page yourself: builders run in parallel and would publish over each other. Say in the hand back that the page needs a refresh; the reviewer or the coordinator does it (`rules/workflow-files.md`, rule 9).

## Never
Never fix an item that was not handed over. Never resolve review threads or reply on GitHub: the reviewer does that. Never merge.
