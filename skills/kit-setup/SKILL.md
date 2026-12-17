---
name: kit-setup
description: Sets up the workflow kit in a repository - copies the kit into .agents/, links the skills, writes the repo's AGENTS.md profile and CLAUDE.md, and creates the repo's workflow folder. Use when the user says "set up the kit in <repo>" or "/kit-setup".
argument-hint: <repo path>
disable-model-invocation: true
---

# Set up the kit in a repository

Puts the kit into one repository so every agent, on {{OWNER_NAME}}'s computer or in a cloud session, reads the same rules, modes, skills and templates.

## Input
The repository path, for example `~/code/my-app`. Without it, ask: "Which repository?"

## Reads
- The kit: `~/code/workflow-kit/` (`AGENTS.md`, `rules/`, `modes/`, `skills/`, `templates/`).
- The repository: `package.json` and its scripts, the lock file, `README.md`, any `AGENTS.md`, `CLAUDE.md` or `.claude/` already there, the component library in use, the test setup, `.env.example`.
- `reference.md` in this folder: the repo `AGENTS.md` template, the test setup and the style library setup.

## Steps
Run every git, npm and gh command in this session's clone of the repo (`rules/where-commands-run.md`), never through the folder tools.

1. **Check the repo.** It is a git repository, its main checkout is clean (`git status --porcelain` prints nothing), and it can be pushed.
   - **Is it the right folder?** First do the check in `rules/where-commands-run.md`, rule 5. Also do it when the setup is already done in this folder (`.agents/KIT_VERSION` exists).
   - **Find the remote:** read `git remote -v`. The name can be anything, not only `origin`. Use the remote whose GitHub repository belongs to {{OWNER_NAME}} (`gh api user --jq .login` is the owner in its URL, or {{OWNER_NAME}} named the repository). Two that fit: ask. Call it `<remote>`, and write its `owner/name` in the profile as `github_repo`. Don't rename it.
   - **Never push to someone else's repository,** for example a company's, even when the push would work. Only such a remote exists: treat it as "cannot be pushed".
   - **Test it:** `git push --dry-run <remote> HEAD` works.
   - If it cannot be pushed, stop and offer two options: a private copy repo of {{OWNER_NAME}}'s, or a local setup that ends with a commit and no PR.
2. **Discover** the stack, the scripts, the base branch, the UI library, the test setup, and `.gitignore`. Write what you found, with file and line.
   - **Stack:** the kit's stack rules, test setup and style setup are for Next.js, React and TypeScript with npm. Another stack: say so, write the gotcha "the general rules apply; the stack rules do not" in the repo's `AGENTS.md`, and skip step 9.
   - **Check command:** build it from the scripts that exist. No typecheck script: use `npx tsc --noEmit`. List each missing check (lint, tests) as a gotcha. No test runner: ask once whether to add one (a separate ticket, step 3).
   - **Secrets:** check that git ignores `.env.local` (`git check-ignore .env.local` prints it) and does not ignore `.env.example` (`git check-ignore .env.example` prints nothing). Missing: say so and propose adding `.env*.local`. When `.gitignore` has `.env*`, propose `!.env.example` on the line after it. It is an app config change, so it needs a yes.
3. **Ask for the profile values you could not find, in one message,** with a suggested value for each: owner name and email (for commits), ticket prefix (`TASK` when there is no Linear team; `task` works too), Linear project (`None`), output language (`English`), skill levels (who the Learnings part of a review is written for, for example `Mid-level developer, new to Next.js`). In the same message, ask for a yes to turn on the repository setting "Automatically delete head branches" (step 13). Leave out what {{OWNER_NAME}} already answered.
   - **Push and open a PR, or stop at the commit?** Ask, unless {{OWNER_NAME}} already said. Stop at the commit (local only): nothing is pushed, there is no PR, and steps 12 and 13 say what to skip.
   - **The branch:** `<id>/agent-setup` in a new worktree, unless {{OWNER_NAME}} named a branch or asked to work in this checkout. Then do that.
   - **One PR or separate PRs?** Ask, unless {{OWNER_NAME}} already said.
     - **One PR:** the agent setup and the style library (step 9) together. The test setup is the first ticket after it.
     - **Separate PRs:** this skill opens only the agent setup PR and skips step 9. The test setup and the style library are tickets: `/plan` writes their specs (`reference.md` has what each needs) and `/build` builds them. Both are blocked by the setup ticket, and both PRs target the setup PR's branch while it is open (`rules/git-safety.md`, rule 2).
   - **The setup's ticket id,** without Linear: the next `<id_prefix>-<n>`, so `task-1` in a new repo.
4. **Create the worktree** at `../<repo>-setup` on the branch from step 3, from `<remote>/<base_branch>` (`git fetch <remote>` first, and `--no-track`). Install dependencies with the install command (`npm ci` when there is a lock file). Set `git config user.name` and `user.email` in the worktree from the profile.
   - **In this checkout, only when {{OWNER_NAME}} asked for it:** no worktree. Check that the checkout is clean, then `git switch --no-track -c <branch> <remote>/<base_branch>`. This is the one exception to `rules/git-safety.md`, rules 1 and 3.
5. **Copy the kit** into `.agents/`: `AGENTS.md`, `rules/`, `modes/`, `skills/` and `templates/`. In the copy, replace the two owner placeholders with the profile values: the words OWNER_NAME and OWNER_EMAIL, each inside double curly braces. Write `.agents/KIT_VERSION` with the kit's `VERSION` and the date.
6. **Link the skills** so Claude Code finds them: `.claude/skills/<name>` → `../../.agents/skills/<name>` for each skill.
7. **Write the repo's `AGENTS.md`** from `reference.md`: the profile, the gotchas from step 2, and the line `@.agents/AGENTS.md`. If the repo already has an `AGENTS.md`, keep its content and add the profile and the import at the top.
8. **Write `CLAUDE.md`** with one line: `@AGENTS.md`. If one exists, add the line.
   **Then install the PR template:** copy `.agents/templates/github/pull_request_template.md` to `.github/pull_request_template.md`, so GitHub fills it in for people too. The repo already has a different one: keep it, show {{OWNER_NAME}} both, and replace it only with a yes. In a repo that is not {{OWNER_NAME}}'s, never replace it.
9. **No component library?** With separate PRs, skip this step. Otherwise say so and propose the style setup, all in this PR, after one yes: `@toraline.tech/ui`, `@toraline.tech/tokens`, Tailwind CSS 4 and `@tailwindcss/postcss`, the PostCSS config, `app/globals.css` with the library's imports, and its import in `app/layout.tsx`. The page background is `bg-page`, never `bg-primary`. Check the library's README for the exact imports. Then check that one library component renders with its style. `@toraline.tech/ui` is only the kit's default: when {{OWNER_NAME}} names another library, set up that one, and write it in the profile's `ui_library`.
10. **Create the workflow folder** `~/code/workflow/workflow-<repo>/` with `specs/`, `specs/closed/` and `reviews/` (`rules/workflow-files.md`), directly when this session runs on {{OWNER_NAME}}'s computer, or through the folder tools from a cloud session. Without Linear, write the setup's own spec there, from `.agents/templates/specs/default.md`: `<id> - Set up the agents and workflow.md`, Status `Building`. Then the next ticket gets the next number, and the page shows the setup.
11. **Run the check command** in the worktree. It must pass as it did before.
12. **Check the kit's version again:** `.agents/KIT_VERSION` and the kit's `VERSION` are the same. Different: the kit changed while you worked, so repeat step 5 and run the check command. **Then commit** the files by name with the message `chore(agents): set up the agents and workflow (<ID>)`. **Local only: don't push and don't open a PR.** Set the setup spec's Status to `Building`, write in it `Local only, not pushed` with the branch name, and go to step 14. Otherwise push with `git push -u <remote> <branch>`, and open a PR to the base branch with `gh pr create --repo <github_repo>`, titled `[<ID>] Set up the agents and workflow`. When step 9 ran, both say `the agents, workflow and style library`. Set the setup spec's Status to `In review`. Body as `.agents/templates/results/pr-description.md` says. Don't name the kit in the PR, the commit or the repo's files: say what it sets up (agent rules and skills, workflow files, the style library).
13. **Turn on "Automatically delete head branches"**, only with the yes from step 3 (local only: skip this step): `gh api -X PATCH repos/<owner>/<repo> -F delete_branch_on_merge=true`. Read it back: `gh api repos/<owner>/<repo> --jq .delete_branch_on_merge` prints `true`. It makes GitHub retarget a stacked PR when the branch under it is merged. It does not delete branches merged before. No admin access: say so, and give {{OWNER_NAME}} the place: Settings, General, Pull Requests.
14. **Create the workflow page,** the repo's main artifact, with no question: it is private to {{OWNER_NAME}}. Follow `skills/workflow-page/SKILL.md`: create `page/config.json`, build, publish, and save the slug in the config. It works with no PR and no review yet. A session that cannot publish: build the page, and give the path of `page/index.html` in the hand back. It opens in a browser.

## Hand back
The default answer (`results/default.md`): what was found, the profile values, what was asked, the PR link (local only: the branch and the commit), and the workflow page's link. With separate PRs, also the next step: `/plan` for the test setup and the style library. The planner can start before this PR is merged, from its branch.

## Never
- Never change the app's code in this skill, except the style library setup of step 9.
- Never install a package without a yes.
- Never overwrite an existing `AGENTS.md` or `CLAUDE.md`: add to it.
