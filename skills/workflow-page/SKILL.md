---
name: workflow-page
description: Builds or refreshes a repo's workflow page - one artifact named "<repo> pr review" with a menu - Planning (the decisions, to read and decide), Work management (tickets, specs and PRs cross-referenced, what blocks what, what is ready) and PR review (each review round in the 6 fixed tabs). Use when the user says "update the page", "refresh the artifact", "create the artifact" or "/workflow-page", and as the last step of every skill that changes a spec, plan, review or PR (`rules/workflow-files.md`, rule 9).
argument-hint: <repo>
---

# Build the workflow page

## Input
The repo name. Its workflow folder is the profile's `workflow_folder` (default `~/code/workflow/workflow-<repo>/`).

## Files
- `build.py` and `template.html` in this folder: the page builder. The builder lives once, in the kit; each repo keeps only its data.
- `workflow-<repo>/page/config.json`: `{"repo", "github", "title", "slug"}`. `slug` is empty until the first publish.
- `workflow-<repo>/page/index.html`: the last page built.

## Steps
1. **Read the config.** None yet: create it with `title` = `<repo> pr review` and the GitHub `owner/name` from the profile's `github_repo` (none: the repo's remote).
2. **Get the data**, in this session's clone or with `gh api` (`rules/where-commands-run.md`):
   - The PRs: `gh api "repos/<owner>/<name>/pulls?state=all&per_page=100"`, reduced to `number, title, state, merged (merged_at not null), head, base, url`, saved as `prs.json`.
   - Linear (when the profile has a Linear project): the project's tickets as `linear.json`, a list of `{id, title, status, url, parent, blocked_by}`.
   - The workflow folder. A session on the user's computer reads it where it is and builds there. A cloud session linked to that computer: list it with `device_list_dir` (recursive), stage every `.md` file and image in `specs/` and `reviews/` with `device_stage_files` (50 per call), plus `build.py` and `template.html`. Copy the staged folder to a new folder under `/home/user/` and build there; publish from `/mnt/project-files/` or `/home/user/`, never `/tmp`.
3. **Build:** `python3 -I build.py <workflow folder> prs.json <repo> index.html [linear.json]`. It prints the number of tickets and reviews, and a `CHECK` line for each thing in an open review that breaks the format (`skills/review-pr/reference.md`: "The issues table", "Issue details", "The Context tab", "The Learnings tab"). Fix them, then build again. Check the script part parses (`node --check` on it) when you changed the template.
4. **Publish** `index.html` as the artifact (a private web page in Claude that holds the built page): a new one with the config's `title` when `slug` is empty (then save the slug), else a new version of `slug`. A session that cannot publish artifacts skips this step and gives the path of `page/index.html`, which opens in a browser. The page keeps data in its own database (the decisions of Planning and the checks of the Learnings topics), so it must declare the capabilities `{"db": {}, "user": {}}`: declare them on a new artifact, and on an old one that does not have them yet. A new version keeps them.
5. **Save** `index.html` and the config back into `workflow-<repo>/page/`. A publish refused because another thread published first: rebuild from the latest files and publish on the live version.

## The decisions of Planning
They live in the page's database, not in the workflow folder: they change many times during a plan, and each change shows without a new build. A new version of the page keeps them. Write one document per decision at `decisions/<number>`, with a dash for a dot (1.7 is `decisions/1-7`), with the database write tool of the artifact:
- `number`, `title`: what must be decided.
- `macro`: the big group, for example `Data model`. `micro` (optional): the smaller group inside it, for example `Accounts`. The same names, letter by letter, in every document.
- `order`: a number. The decisions follow it, and a group stands where its first decision is.
- `status`: `deciding now`, `to decide`, `partly decided` or `decided`.
- `decision`: what the user decided, in one line. Empty while it is open.
- `detail`: Markdown with what the user needs to decide: the question, an example, the options with their trade-offs, the recommendation. Headings start at `####`.

Write one document per big group at `overviews/<name>`, for example `overviews/data-model`:
- `macro`: the group's name, the same letters as in its decisions.
- `body`: Markdown that explains how the group works: its parts, how they relate, an example. Headings start at `####`. A diagram is an inline `<svg>` with no blank line inside, no classes and no `<style>`; its colors are `currentColor` and the page's variables (`var(--teal)`, `var(--mute)`, `var(--panel)`), so it works in dark mode. Don't list the decisions: the page does.

Update the overview each time a decision changes how the group works. The user reads there and answers in the conversation. The approved plan is still the plan file in `specs/`.

## What the page shows
- **Planning:** the first tab. On the left, the big groups and the smaller groups inside them, each with how many decisions are decided. On the right, the picked group has two tabs. **Decisions:** one line per decision, with its status and what was decided. A click opens its details under the line. "Deciding now" starts open. "Hide the decided ones" filters the lines. **Overview:** what is decided, taken from the decisions, and how the group works. A page with no decisions opens on Work management.
- **Work management:** counts (tickets, ready, building, in review, merged); each plan's tickets in order with status, spec version, PR and what each waits on; "Ready" when the spec is Approved, there is no PR, and every blocker is merged (or exactly one has an open PR: "Ready (stack)"). Each ticket shows its own PR; there is no separate list of PRs. Picking a ticket or a plan opens its spec or plan on the right; a ticket with no spec yet shows its title, what it adds, its blockers and size.
- **Work management picker:** a narrow left list with Open and Closed tabs (closed = merged, closed, or the spec is in `specs/closed/`) and a search box.
- **Ticket tree:** the open tickets as a tree of what blocks what. Top level: no open blocker. A ticket with two open blockers is shown in full under the first and as a dashed link under the others. Merged blockers are listed on each ticket. Picking a ticket opens its spec in Work management.
- **PR review:** a left bar with Open and Closed tabs, a search box, and one entry per `reviews/<id>/` with its state (Building, Waiting for review, Waiting for you, Drafts to approve, Comments posted, Building fixes, Re-review, Merged, Closed), from the round's Status line and the PR. The state also shows next to the title. The sidebar shows only that short state, never details. Details (what is waiting on whom) come from the round's `**Now:**` line, shown under the title in the main content, and only when the round has one. The latest round is split into Issues (the table from `issues.md`, then the title "Issues", then one line per issue with its State at the end; a click opens its details: a headline with Status, Decision, Blocker, Effort and File always in the same place, and a two-column table with the parts; anything that is not an issue or a question shows in Other), Draft comments (the review body, then each issue's draft), Context, Learnings (each topic has a checkbox, saved for the person who checks it and kept by the topic's name across rounds and PRs; a filter hides the checked ones), Screenshots (only when there are any; local images are embedded), History (with `log.md`), Other.

## Never
Never publish a page that holds a secret, a token or a private person's data. The page is private to its owner until they share it.
