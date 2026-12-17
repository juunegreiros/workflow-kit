---
name: kit-sync
description: Updates a repository's .agents/ copy of the workflow kit from ~/code/workflow-kit and records the kit version. Use when the user says "sync the kit", "update the kit in <repo>" or "/kit-sync".
argument-hint: <repo path>
disable-model-invocation: true
---

# Sync the kit into a repository

## Input
The repository path. Without it, ask.

## Steps
1. Read `.agents/KIT_VERSION` in the repo and the kit's current version. Same version: say so and stop.
2. **The setup is not merged yet** (its PR is open, or its spec says `Local only, not pushed`): do the update on the setup branch itself, as a new commit, with no new PR. Local only: don't push it. Otherwise use a worktree on a branch `chore/agents-update-<version>` (`rules/git-safety.md`). Compare each kit file with the repo copy: `AGENTS.md`, `rules/`, `modes/`, `skills/`, `templates/`. Compare `.github/pull_request_template.md` too, with the kit's `templates/github/pull_request_template.md`.
3. A repo file that differs from **its own previous kit version** was edited in the repo. Don't overwrite it: list it and ask what to keep. The same for a `.github/pull_request_template.md` that did not come from the kit. None in the repo: add it.
4. Copy the rest, with the two owner placeholders replaced by the profile values, as `/kit-setup` step 5 does. (When comparing in steps 2 and 3, a replaced placeholder is not a difference.) Add a `.claude/skills/` link for each new skill; remove the link of a skill the kit removed.
5. **New profile keys:** when the kit's profile (`skills/kit-setup/reference.md`) has keys the repo's `AGENTS.md` profile lacks (for example `owner_email`, `install_command`), ask for them in one message with a suggested value for each, and add them. Update `.agents/KIT_VERSION`.
6. Run the check command and commit. On the setup branch, step 2 says what to push. Otherwise push, and open a PR titled `Update the agent setup`, with the changelog lines under "What this PR does" (`.agents/templates/results/pr-description.md`). Don't name the kit.

## Hand back
The default answer: files changed, files kept, the PR link.

## Never
Never touch the repo's own `AGENTS.md` profile or gotchas, or any app code.
