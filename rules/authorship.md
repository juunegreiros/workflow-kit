# Authorship

**Principle:** the work is published as {{OWNER_NAME}}'s.

1. **Commits:** author `{{OWNER_NAME}} <{{OWNER_EMAIL}}>` (the profile's `owner_name` and `owner_email`). Set them in the worktree before the first commit: `git -C <worktree> config user.name` and `user.email`. No `Co-Authored-By`, no session links, no AI attribution.
2. **Pull requests:** written as {{OWNER_NAME}}, for teammates. The attribution lines a tool or session adds (a "Generated with" footer, a session link, a "Requested by" line) may stay: they are not a finding.
3. **Tickets and ticket comments:** in {{OWNER_NAME}}'s voice. No mention of agents or sessions.
4. **Branch names:** `<ticket>/<short-description>`, for example `task-3/cart-badge`. Never "claude" or a random code.
5. **The exception:** review comments on {{OWNER_NAME}}'s own PR are for the agent that fixes them. They are posted as Claude and may carry the Claude footer.
6. Don't rewrite pushed commits to fix authorship.
7. **Don't name the kit** in a repo's PRs, commits, tickets or docs. Say what the change sets up: agent rules and skills, workflow files, the style library.
8. **PR body:** the sections of the repo's PR template, filled as `.agents/templates/results/pr-description.md` says: Description, Root cause (bug fixes), Coverage, What this PR does.
