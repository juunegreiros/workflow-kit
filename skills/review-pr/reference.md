# PR review answer: details

## Files, in `reviews/<id>/` of the workflow folder
| File | Holds |
|---|---|
| `review-v<n>.md` | One round, from `.agents/templates/results/pr-review.md`. Never rewrite an earlier round |
| `review-v<n>/` | Screenshots of that round, taken on the reviewed commit |
| `issues.md` | The issues table: every issue, one row each. Updated on every event |
| `log.md` | One entry per event, newest first: date, what happened, links |

## Issue ids
`F1` an issue, `Q1` a question for {{OWNER_NAME}}.

The Issues part holds only these two, each with its details. Nothing else goes there: acceptance criteria, the checklist and extra notes go in Other.

## The issues table
Five columns: `ID` · `Issue` · `From` · `Decision` · `State`. The same table is in `issues.md` and in the round. Everything else (why, options, severity, effort, who else saw it, the commit of the fix) goes in the issue's details, never in the table.

- **Issue:** a short name, at most 12 words, that says what is wrong for a person. The heading of its details uses exactly the same words: `### F1: <name>`. The name never changes between rounds; a re-review keeps it and says "Fixed in abc1234" in the details, not in the heading.
- **From:** one value. `pr-reviewer` (the reviewer agent) · `notes` ({{OWNER_NAME}}'s notes) · `other comments` (anyone else: a comment on the PR, a bot, another agent). Two sources: the one that reported it first.
- **Decision:** one value. `waiting decision` · `fix in this pr` · `closed` (no fix in this PR: kept as it is, moved to a ticket, or a question answered; the details say which).
- **State:** one value:

| State | When |
|---|---|
| `reviewing` | The reviewer is still checking it |
| `waiting review from {{OWNER_NAME}}` | Written; {{OWNER_NAME}} has to read it, or approve its draft comment |
| `wait decision from {{OWNER_NAME}}` | {{OWNER_NAME}} has to pick an option or answer a question |
| `drafting comments` | Decided `fix in this pr`; the reviewer is writing the draft comment |
| `fixing comments` | The comment is posted and the builder is fixing it |
| `re-reviewing` | The fix is pushed; the reviewer is checking it |
| `ready to merge` | The fix is confirmed |
| `closed` | The PR is merged, or the Decision is `closed` |

## Issue details
Every issue in the table has its details in the latest round, also a fixed one: copy them forward and say the result. The page shows only the latest round.

1. **Title:** `### F1: <name>`. The page shows it as a line that opens and closes, with the State at the end.
2. **Headline,** one line: ``**File:** `path:line` · **Effort:** 2 · **Blocker:** No``. The page adds Status and Decision from `issues.md`, always in the same place, so never type them here.
   - **File:** the path and the line, so it can be searched in the codebase. More than one file: the one to open first.
   - **Effort:** Fibonacci points, 1, 2, 3, 5, 8 or 13. 1 is a one-line change; 13 means split it.
   - **Blocker:** Yes or No ("Blocker or not", below).
3. **Content,** one `####` heading per part, in this order. The page shows them as a table with the part's name on the left.
   - `#### Description`: plain English, what is wrong and who it hurts.
   - `#### Real-world scenario`: only when it helps. A person, what they do, what they see.
   - `#### What is happening in the code`: also plain English, with the code name in brackets as the explanation. Say what a test proved and what is a guess. Last line: how you checked it.
   - `#### The fix`: the options, each with a description in plain English and the code before and after. Run the example when you can, and say if you did.
   - `#### Draft comment`: the comment, ready to post, so {{OWNER_NAME}} can approve it while reading. When {{OWNER_NAME}} must choose, draft it for the option you recommend and say so.

Blockers come first, then the order to read them in.

## Notes from {{OWNER_NAME}}
A note never stays in the review as a note, and there is no "{{OWNER_NAME}}'s notes" or "questions" part under Issues. For each one:
- It matches an issue: merge it into that issue.
- It is a new problem: write a new issue, with the next `F` number and From `notes`.
- It is a question about an issue: rewrite that issue's details so they answer it.
- It is any other question: answer it under Other.

Then tell {{OWNER_NAME}} what each note became ("your note 2 is now F3"). The note itself is quoted under History.

## The Context tab
Every round has the whole Context, not only what changed. Three sections come first, in this order: `### Context you need before reading` (plain English, the words and acronyms to know), `### What this PR does`, `### How the new flow works` (numbered steps). Then as many other sections as help.

## The Learnings tab
A reader who finishes it can explain the whole PR to someone else. It covers everything the PR uses, not only what the review found wrong. Three sections, in this order: `### Topics in this PR`, `### Topics explained`, `### Lessons from the review`.

1. **Find the topics from the diff, not from memory.** Go through every changed file, and list each:
   - **tool:** a package, a command, a service, a config file and each setting in it;
   - **language feature:** syntax a reader may not know, for example `satisfies` or a Makefile function;
   - **concept:** an idea the code depends on, for example idempotency or a foreign key;
   - **pattern:** a way of organizing code, for example the repository layer.
2. **Check that nothing is missing:** every changed file is in the "Where" of at least one topic. For a generated file (a lock file), the topic is what generates it.
3. **Order them to learn:** a topic comes after the ones it needs, and "Learn first" names those.
4. **Explain each one** under `#### <n>. <name>`, with the name and the number of the table. Each part starts with `- **<label>:**`, as in the template: the page shows the parts as a table. Indent a code block of a part by 2 spaces.
5. **Explained in an earlier PR of this repo:** keep its row and its heading. Write only `**Explained in:** <ticket id>` and the "In this PR" part.
6. **The profile's `skill_levels`** decides how much each explanation says. It never removes a topic.
7. **A re-review** copies the whole tab forward, and adds the topics of the new commits.

## Fixes that wait for a merge
A fix that depends on another PR (a conflict, a shared file) goes to the builder only after that PR merges, so the builder starts from the merged base.

## Removed findings
A finding that {{OWNER_NAME}} drops, or that a kit change says is not a finding (for example a PR's attribution footer), is deleted from the review and from `issues.md`, with one line under History saying why. It is not kept as "Closed" or "Ignored".

## Status and the Now line
- `**Status:**` holds exactly one of the template's states (for example `Waiting for your notes`), nothing after it. The page shows it in the sidebar.
- When the state alone does not say what is happening, add one `**Now:**` line under the title: in plain words, what is fixed or not, what is posted or not, and who must do what next. Remove it when the state says it all. The page shows it in the main content, under the title.

## Issues that need a decision
An issue whose fix {{OWNER_NAME}} must choose, or whose fix changes what a person sees, never has a bare proposal. Under "The fix":
1. Every option you considered, also the ones that don't work (say why) and the idea {{OWNER_NAME}} suggested. For each: how it fixes it, what a person sees, what it costs, the test result with its numbers.
2. One recommended option, and why. Then "You decide between ...".
3. In the issues table: Decision `waiting decision` (or `fix in this pr` when only the way to fix it is open), State `wait decision from {{OWNER_NAME}}`.

## Blocker or not
**Yes:** a security hole, lost or wrong data, a missing permission check, a bug everyone in the flow hits, a broken repo rule in the code. **No:** everything else, also a broken rule in the PR text. An attribution footer is not an issue. For small naming or wording, say "Small:" at the start of the Description.

## Line numbers
Compute the line in the file after the change from the hunk header (`@@ -a,b +c,d @@`): `c` plus the position in the hunk. Check it against the file.

## Draft comments
Each draft is in its issue's details (`#### Draft comment`). `## Draft comments` holds only the review body; the page's Draft comments tab collects both. A posted draft starts with `Posted: <link>`.
- **Own PR:** written for the agent that fixes it. One bold line with what to change; the code quoted; why ({{OWNER_NAME}}'s decision when there is one); the suggestion; how to check the fix. No question.
- **Someone else's PR:** in {{OWNER_NAME}}'s voice, for the author. The same parts; may end with one direct question. Never posted by the agent.

## Never
Text like `<title>` outside code marks: the page reads it as a tag and hides what follows.
