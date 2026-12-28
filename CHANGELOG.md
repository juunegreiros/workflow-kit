# Changelog

Newest first. `/kit-sync` copies the lines of each new version into the sync PR. A version that only helps new setups says `Sync: not needed`.

## 0.4.1 · 2026-12-28
- In Planning, the Overview tab no longer repeats the decisions: it shows only how the group works. The decisions are in the Decisions tab. A long link no longer makes the page wider than a phone screen.

## 0.4.0 · 2026-12-27
- The shared files no longer name a person: they say "the user", the person who runs the session. The profile has no `owner_name` and `owner_email`, and commits use the name and email of each person's own git config. `/kit-sync` replaces the names in the copy and removes the two profile lines.
- `/plan` is easier to read. The case where the tickets already exist has its own section. The check that the agent files are on the base branch is gone from the plan, because `/next-tickets` and `/build` already do it, right before the code starts.
- Specs and plans no longer have "Approved by": the Status `Approved` is enough.

## 0.3.2 · 2026-12-27
- The workflow page has a new first tab, Planning: the decisions of a plan in groups, one line per decision, and a click opens its details. A checkbox hides the decided ones. Each group also has an Overview tab: what is decided, and how it works. All of it is saved in the page's database, so a change shows without a new build (`skills/workflow-page/SKILL.md`, "The decisions of Planning").
- In a PR review, each issue is now one line that opens and closes, so the page is short to scan.

## 0.3.1 · 2026-12-27
- The skill `continue` is now `continue-ticket`: type `/continue-ticket <ticket id>`. Claude Code already uses `/continue` to open an earlier conversation, and its documentation says that a skill cannot replace that name. `/kit-sync` adds the new link in `.claude/skills/` and removes the old one.
- The Learnings tab of the workflow page is easier to read: the topics are a real table, a click on a topic goes to its explanation, and each explanation shows its parts in rows, as the issues do. Before, a review without the header row of the table showed the topics as one paragraph.
- Each topic in the Learnings table has a checkbox to mark it as studied, and "Hide the topics I checked" filters the table. The checks are private, stay after a refresh of the page, and follow the topic's name to later rounds and PRs. A page published before needs the capabilities `db` and `user` declared once (`skills/workflow-page/SKILL.md`, step 4).
- The workflow page prints a `CHECK` line when the topics table has no header row.

## 0.3.0 · 2026-12-27
- The Learnings part of a PR review explains every tool, language feature, concept and pattern the PR uses, in the order to learn them. Before, its content was not defined, so it covered mostly the review's findings. Those are now its last section, "Lessons from the review".
- `skill_levels` decides how much each explanation says. It never removes a topic.
- The workflow page prints a `CHECK` line when a topic has no explanation.

## 0.2.0 · 2026-12-17
- `AGENTS.md`, 16 general rules and 6 stack rules for Next.js, React and TypeScript.
- 6 work modes: planner, builder, reviewer, designer, debugger, coordinator.
- 12 skills: `kit-setup`, `kit-sync`, `plan`, `next-tickets`, `build`, `review-pr`, `post-review`, `fix-pr`, `close-ticket`, `bug-bash`, `continue`, `workflow-page`.
- 9 templates in `templates/`: specs `default`, `bug`, `plan`, `pr-review`; results `default`, `plan`, `pr-review`, `pr-description`; the GitHub PR template.
- The templates are inside the kit, in `templates/`.
- New profile key `skill_levels`: who the Learnings part of a review is written for.
- New feature branch mode: one branch and one PR for a whole feature, one commit per ticket (`rules/git-safety.md`, rule 1).
- The workflow folder is read from the profile's `workflow_folder`.
