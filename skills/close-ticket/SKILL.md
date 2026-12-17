---
name: close-ticket
description: Coordinator skill - after the person merges a PR, closes the ticket's workflow files, removes its worktree, and names the tickets that are now unblocked. Use when the user says "<id> is merged", "close <id>" or "/close-ticket".
argument-hint: <ticket id>
disable-model-invocation: true
---

# Close a ticket after the merge

## Input
The ticket id. In feature branch mode, the parent id: steps 2 and 6 then cover every ticket of the feature.

## Steps
1. **Check the merge:** the PR is merged, and its merge commit is in the base branch: `git merge-base --is-ancestor <merge commit> <remote>/<base_branch>`, after a fetch. Not merged: stop and say so. Merged into another branch: the code is not in the base branch, so don't close the ticket. A merged PR can't be reopened: propose a new PR with the same code into the base branch.
2. **Set the spec's Status** to `Merged` and move the spec, and every older version, to `specs/closed/`.
3. **Close the review:** add `Review status: done` with the date to `reviews/<id>/log.md`; every issue in `issues.md` gets State `closed`.
4. **Remove the worktree** of the ticket, after checking its commits are in the base branch (`rules/git-safety.md`, rule 10).
5. **Stacks:** before the next merge, the PR stacked on this one must target the base branch. Check it (`rules/git-safety.md`, rule 2). It still targets the merged branch: retarget it with `gh pr edit <number> --base <base_branch>`, and tell its builder to merge the base branch in. Tell {{OWNER_NAME}} not to merge it before that.
6. **Linear:** move the ticket to the profile's finished status (for example Needs QA). Never to Done without a yes.
7. **Find what is unblocked now**, as `/next-tickets` does, and list it.

## Then
Refresh the workflow page: follow `skills/workflow-page/SKILL.md` for this repo (`rules/workflow-files.md`, rule 9). Say in the hand back that the page is updated, with its link.

## Hand back
To {{OWNER_NAME}}: what was closed, and the tickets now ready. Ask: "Send these to builders?"
