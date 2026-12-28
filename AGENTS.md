# Guidelines for people and agents

Version 0.4.0 · Last updated 2026-12-27

For people: how code is written, reviewed and explained in every project that uses this kit.
For agents: read every file below before you work. The repo's own `AGENTS.md` adds to these rules. When the two disagree, follow the repo and say so.

**The user,** in every file here, is the person who runs the session. The team shares these files, so they never name a person.

## Your work mode
Your spec names your agent type (`**Agent:**`). Read `modes/<agent>.md` first: planner, builder, reviewer, designer or debugger. The session that the user talks to about the whole project, and that starts the others, is the coordinator: `modes/coordinator.md`.

## The principles
@rules/principles.md

## How agents work
@rules/communication.md
@rules/verify.md
@rules/ask-first.md
@rules/authorship.md
@rules/git-safety.md
@rules/shell-commands.md
@rules/workflow-files.md
@rules/where-commands-run.md

## How code is written
@rules/reuse-first.md
@rules/change-scope.md
@rules/code-design.md
@rules/documentation.md
@rules/security.md
@rules/testing.md

## Stack rules (Next.js)
Read the file before you change a matching file.
- `rules/stack/typescript.md`: any `.ts` or `.tsx` file
- `rules/stack/react.md`: any `.tsx` file
- `rules/stack/nextjs.md`: `app/`, `src/app/`, `middleware.ts`, `next.config.*`
- `rules/stack/api-calls.md`: calls to an outside API, in `lib/` or `src/lib/`
- `rules/stack/api-routes.md`: the app's own API, `route.ts` files and `api/`
- `rules/stack/tanstack-query.md`: files that use `@tanstack/react-query`

## Review
@rules/review-checklist.md
