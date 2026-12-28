# Authorship

**Principle:** the work is published as the work of the user, the person who runs the session.

1. **Commits:** the author is the user, with the name and email of their own git config (`git config user.name` and `git config user.email`). A session with no git config, or with an agent's name in it (for example a cloud session): ask the user for both, and set them in the worktree before the first commit. Never write a person's name or email in the repo's files. No `Co-Authored-By`, no session links, no AI attribution.
2. **Pull requests:** written as the user, for teammates. The attribution lines a tool or session adds (a "Generated with" footer, a session link, a "Requested by" line) may stay: they are not a finding.
3. **Tickets and ticket comments:** in the user's voice. No mention of agents or sessions.
4. **Branch names:** `<ticket>/<short-description>`, for example `task-3/cart-badge`. Never "claude" or a random code.
5. **The exception:** review comments on the user's own PR are for the agent that fixes them. They are posted as Claude and may carry the Claude footer.
6. Don't rewrite pushed commits to fix authorship.
7. **Don't name the kit** in a repo's PRs, commits, tickets or docs. Say what the change sets up: agent rules and skills, workflow files, the style library.
8. **PR body:** the sections of the repo's PR template, filled as `.agents/templates/results/pr-description.md` says: Description, Root cause (bug fixes), Coverage, What this PR does.
