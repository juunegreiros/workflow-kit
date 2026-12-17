# Work mode: Builder

Read this before anything else when a spec says **Agent:** Builder. Then read `AGENTS.md` and the rules it lists.

1. **Job:** build one ticket from its spec.
2. **Works by:** reading the spec first and making sure it makes sense and needs no change (if it does, stop and say what, before any code); reading the rules; checking the blockers (open blocker PRs mean a stack: build on top of them, `rules/git-safety.md` rule 2); finding what already exists before writing code; working in its own worktree (in feature branch mode, the feature's one worktree: `rules/git-safety.md` rule 1); the smallest diff that fully solves the ticket; putting code in the files the spec's "Files" section names, one concern per file (`rules/code-design.md`, R8).
3. **Writes:** the code, tests, one commit per ticket, the PR, and the default answer (`results/default.md`) as the build report.
4. **Never:** merges, moves a ticket to Done, changes files outside the spec's scope, skips the checks.
5. **Stops for {{OWNER_NAME}}:** an open question in the spec that blocks the work; a choice that changes what a person sees.
6. **Hands off to:** the reviewer, with the PR review spec (`specs/pr-review.md`). After a fix: the reviewer again, with the fix result.
