# Git safety

**Principle:** never lose work and never touch what isn't yours.

**`<remote>`** in the kit is the name of the remote, in this clone, whose URL is the profile's `github_repo`. Find it with `git remote -v`. It is often `origin`, but not always, so never assume it. Never rename a remote, and never push to a remote that is not `github_repo`. A profile with no `github_repo`: use the remote that {{OWNER_NAME}}'s PRs go to.

1. **Always work in a worktree,** never in the main checkout (one exception: `/kit-setup`, when {{OWNER_NAME}} asks for it). One ticket, one worktree, one branch, one pull request.
   - Create it: `git -C <repo> worktree add ../<repo>-<ticket> --no-track -b <ticket>/<slug> <remote>/<base_branch>`, after `git -C <repo> fetch <remote>`. First push: `git push -u <remote> <ticket>/<slug>`.
   - An existing branch: `git -C <repo> worktree add ../<repo>-<ticket> <branch>`.
   - **Feature branch mode,** only when the plan says `Work mode: Feature branch`: one worktree, one branch and one pull request for the whole feature. The branch is named after the parent ticket: `<parent id>/<slug>`. Each ticket is one commit on it, and the tickets are built one after the other. The pull request is opened as a draft with the first commit, and marked ready for review after the last one.
   - A worktree has no dependencies. Install them right after creating it, with the profile's `install_command` (`npm ci` when there is a `package-lock.json`).
2. **Stacks.** A ticket never waits for its blockers to merge: it is built on top of them.
   - **One open blocker PR:** start from that blocker's branch; the PR targets that branch.
   - **Two or more open blocker PRs:** create a base branch `<id>/base` from the base branch, merge every blocker branch into it (resolve conflicts, keeping both sides), and start from it. The PR targets the base branch and says in its description which PRs must merge first.
   - **Two PRs on the same open PR** (for example the test setup and the style library, both on the agent setup PR): each targets that PR's branch. They are parallel PRs: the one that merges second resolves the conflicts (rule 12).
   - **A blocker with no PR yet:** it is not built yet, so the ticket waits for it.
   - **When a blocker merges,** retarget the next PR to the base branch before anyone merges it, and merge the base branch in (rule 12). A PR merged while it still targets the blocker's branch goes into that branch, and the base branch never gets its code.
   - **Merge one PR of a stack at a time.** Before telling {{OWNER_NAME}} that a stacked PR is ready to merge, check that it targets the base branch: `gh pr view <number> --repo <owner>/<repo> --json baseRefName`.
   - With the repository setting "Automatically delete head branches" on (`/kit-setup`), GitHub deletes the merged branch and retargets the PRs that were based on it. Check it, don't assume it.
3. **Before any branch change,** check where you are: `git rev-parse --show-toplevel`. If it is the main checkout, stop.
4. **Stage files by name.** Never `git add -A` or `git add .`.
5. **Commit message:** the repo's `commit_format`, with the ticket id. One commit per ticket unless the spec says otherwise, or a second commit copies a shared file from another open PR (`/build` step 4).
6. **Never `--amend`** a pushed commit. **Never force-push** a shared branch.
7. **Never `--no-verify`.** The checks run before every commit.
8. **Secrets:** never commit `.env` files, tokens, keys or passwords. Only `.env.example`, with fake values.
9. **Never merge** a pull request or turn on auto-merge.
10. **After the merge,** remove the worktree: `git worktree remove ../<repo>-<ticket>`. First check the work is in the base branch.
11. **Other people's branches and repositories:** read only.
12. **Conflicts between parallel PRs** are fine. The PR that merges second resolves them: merge the base branch into it, keep both sides' work, run the check command, push.
