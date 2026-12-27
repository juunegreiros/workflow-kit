# Repo AGENTS.md template

```markdown
# {{REPO}}

{{One sentence: what this app is and who uses it.}}

@.agents/AGENTS.md

## Profile

| Key | Value | Meaning |
|---|---|---|
| `owner_name` | {{Name}} | Commit author name; who agents ask and write for |
| `owner_email` | {{email}} | Commit author email |
| `github_repo` | {{owner/name}} | The only repository agents push to. The remote with this URL is `<remote>` in the kit |
| `id_prefix` | {{ABC, TASK or task}} | Ticket ids: the Linear team key, or `TASK` (or `task`) when there is no Linear team |
| `linear_project` | {{name or "None"}} | Where this repo's tickets go |
| `base_branch` | {{main}} | Where worktrees start and PRs go |
| `install_command` | {{npm ci}} | Installs dependencies in a new worktree |
| `check_command` | {{built from the scripts that exist, for example `npx tsc --noEmit && npm run build`}} | Must pass before every commit |
| `commit_format` | `type(scope): summary (<ID>)` | Commit message |
| `output_language` | {{English}} | Language of what agents write for people |
| `workflow_folder` | `~/code/workflow/workflow-{{REPO}}/` | Specs, answers and reviews |
| `skill_levels` | {{Mid-level developer}} | Who the Learnings part of a review is written for: how much each explanation says, never which topics it has |
| `ui_library` | {{@toraline.tech/ui or the repo's own}} | Components to use first |

## Stack
{{Framework and version, language, styling, tests, package manager, Node version.}}

## Commands
| What | Command |
|---|---|
| Install | {{}} |
| Run | {{}} |
| Test | {{}} |
| Check | {{}} |

## Gotchas
- {{What surprises someone new in this repo, with file and line.}}

## Rules for this repo only
- {{or "None"}}
```

# Test setup

For a Next.js and React repo with no tests. Tested with Next.js 15, React 19 and TypeScript 5. Check the current versions before you install.

- **Packages (dev):** `vitest`, `@vitejs/plugin-react`, `jsdom`, `@testing-library/react`, `@testing-library/user-event`, `@testing-library/jest-dom`. Check each one's `engines` against the oldest Node version the repo uses (README, devcontainer, CI): `npm view <package>@<version> engines`.
- **Node 20:** the newest `vitest`, `jsdom` and `@testing-library/jest-dom` need Node 22 or newer (checked 2026-12-17). Use `vitest` 4.1.12, `jsdom` 29.1.1 (needs Node 20.19 or newer) and `@testing-library/jest-dom` 6.9.1.
- **Script:** `"test": "vitest run"`.
- **`vitest.config.mts`:** the React plugin, the repo's import alias (for example `@` for the repo root), and two projects: `server` (environment `node`, `**/*.test.ts`) and `components` (environment `jsdom`, `**/*.test.tsx`, with the setup file). Limit `include` to the code folders. When the code imports `server-only`, alias it to `node_modules/server-only/empty.js`.
- **`vitest.setup.ts`:** imports `@testing-library/jest-dom/vitest`, and runs Testing Library's `cleanup` after each test.
- **One real test** of something the app already does, next to the file it tests. Break the code once to see the test fail, then undo that.
- **Profile:** add the Test command, and `npm test` to `check_command`.

# Style library setup

- **Packages:** `@toraline.tech/ui`, `@toraline.tech/tokens`, `tailwindcss` 4, `@tailwindcss/postcss`.
- **`postcss.config.mjs`:** the `@tailwindcss/postcss` plugin.
- **`app/globals.css`:** `tailwindcss`, then the library's imports. Check the library's README for the exact ones.
- **`app/layout.tsx`:** imports `globals.css`, and sets the fonts the library needs. The page background is `bg-page`, never `bg-primary`.
- **Where to import it:** only in `"use client"` files (`rules/stack/nextjs.md`, rule 8).
- **Check:** one library component renders with its style, from a `"use client"` file, and the `next build` route table has no jump of about 90 kB. Remove it afterwards, unless the spec keeps it.
- **Profile:** `ui_library`, and a gotcha that names the CSS imports that must stay.
