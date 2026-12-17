---
name: build
description: Builder skill - builds one ticket from its approved spec, in its own worktree, from checking the spec to an open PR, then hands the PR to the reviewer. Use when the user or the coordinator says "build <id>" or "/build".
argument-hint: <ticket id>
disable-model-invocation: true
---

# Build one ticket

Read `.agents/modes/builder.md` first.

## Input
The ticket id. The spec is `<id> - <description>*.md` in the workflow folder's `specs/` (the highest version).

## Steps
1. **Read the spec.** Make sure it makes sense and needs no change: the goal is clear, the acceptance criteria can be checked, the files it names exist, nothing contradicts the code. If it needs a change, stop and say exactly what, before any code.
2. **Check the kit is on the branch you start from:** `.agents/` exists on `<remote>/<base_branch>` or on the stack's base. Not on the base branch, but the setup PR is open: the setup ticket is a blocker, so start from its branch. The setup is local only (a setup spec that says `Local only, not pushed`): start from that local branch, build and commit, and ask {{OWNER_NAME}} before the first push. No setup at all: stop, `/kit-setup` is the blocker. **Check the blockers** (`rules/git-safety.md`, rule 2). Every open blocker PR is built on: one, start from its branch; two or more, start from a `<id>/base` branch that merges them all in. A blocker with no PR yet: stop, it isn't built.
3. **Create the worktree and branch** `<id>/<short-description>` in this session's clone (`rules/git-safety.md`, `rules/where-commands-run.md`). Install dependencies with the profile's `install_command`, and set the git author from the profile. No `owner_email` or `install_command` in the profile: use the author of the latest commit on the base branch, and the install command the lock file implies (`npm ci` for `package-lock.json`), say so in the hand back, and ask for `/kit-sync`. Set the spec's Status to `Building`.
4. **Find what exists** (`rules/reuse-first.md`). Read the files in "Read first" and "What exists already". For a file the plan shares between tickets (types, constants), check the open PRs first (`gh api repos/<owner>/<repo>/pulls`, then their files); if one adds it, copy it from that branch byte for byte, so the two PRs merge cleanly.
5. **Build** only what the spec's scope lists (`rules/change-scope.md`), with tests when the repo has a test setup (`rules/testing.md`); without one, write the manual checks (curl, browser) in the build report. Follow the stack rules for each file you touch.
6. **Remove any test-only change** (a seed, a log), then **run the check command** from the profile. Fix until it passes. After 3 failed runs on the same error, stop and report it.
7. **Check your own change** with `rules/review-checklist.md`. Fix what you find.
8. **Try it** in the app when it has screens: phone and desktop size. Look at each screenshot for unreadable text or broken layout. Save the screenshots in `reviews/<id>/screenshots/` (the review page shows them in its Screenshots tab). Note what you saw.
9. **Commit** (files by name, `commit_format`), push.
10. **Open the PR** to the base branch (or the blocker's branch when there is one open blocker; with several, the base branch, listing in the description the PRs that must merge first). Title `[<id>] <ticket title>`. Body: the sections of the repo's `.github/pull_request_template.md` (none: `.agents/templates/github/pull_request_template.md`), filled as `.agents/templates/results/pr-description.md` says: Description, Root cause (only for a bug fix), Coverage, What this PR does. Read it back before you open the PR: no comment or empty section is left, and every changed file is covered. Assign {{OWNER_NAME}}; don't request their review, because they are the PR's author and GitHub refuses it.
11. **Write the build report** from `.agents/templates/results/default.md` in `specs/` as `<id> - build report.md`.
12. **Write the PR review spec** from `.agents/templates/specs/pr-review.md`, mode "Own PR", round 1, as `reviews/<id>/<id> - PR review spec.md` (`rules/workflow-files.md`, rule 10).
13. **Hand off** to the reviewer thread, or, when there is none, ask the coordinator to start one, with the PR link, the commit, the PR review spec path. Set the spec's Status to `In review`. Update the ticket in Linear to In Review.

## Feature branch mode
When the plan says `Work mode: Feature branch` (`rules/git-safety.md`, rule 1), these steps change:
- **Step 3:** the first ticket creates the worktree and the branch `<parent id>/<short-description>`. Every later ticket uses the same worktree, after the ticket before it is committed. The tickets are built one after the other, never in parallel.
- **Step 9:** one commit for this ticket, then push.
- **Step 10:** the first ticket opens the PR as a draft (`gh pr create --draft`), titled `[<parent id>] <feature title>`. Every later ticket adds its part to the PR description. There is no new PR.
- **Steps 12 and 13:** only after the last ticket's commit. Mark the PR ready (`gh pr ready <number>`), write one PR review spec under the parent id, set every ticket's spec to `In review`, and hand off to the reviewer.

## Then
Don't refresh the workflow page yourself: builders run in parallel and would publish over each other. Say in the hand back that the page needs a refresh; the reviewer or the coordinator does it (`rules/workflow-files.md`, rule 9).

## Hand back
First re-read the kit's `VERSION`. If it changed since you started, re-read the changed skills and rules (`CHANGELOG.md`), follow them for the steps left, and say so.

To the coordinator and {{OWNER_NAME}}: the PR link, the build report path, and the screenshots {{OWNER_NAME}} can add to the PR (file names).

## Never
- Never change files outside the spec's scope. Never merge.
- Never commit when the check command fails.
