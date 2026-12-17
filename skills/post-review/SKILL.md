---
name: post-review
description: Reviewer skill - posts the draft comments the person approved as one GitHub review (event COMMENT) on their own PR, then sends the fix list to the builder. Use when the user says "post the comments", "post them" or "/post-review".
argument-hint: <ticket id or PR>
disable-model-invocation: true
---

# Post the approved review and hand it to the builder

Read `.agents/modes/reviewer.md` first.

## Input
The ticket id or the PR. Each draft is in its issue's "Draft comment" part, and the review body under "Draft comments", in the latest `reviews/<id>/review-v<n>.md`.

## Steps
1. **Check the mode.** Someone else's PR: stop and say "On someone else's PR I don't post; the drafts are ready for you to post."
2. **Check the approval.** {{OWNER_NAME}} approved these drafts in this conversation (all, some, or with changes). "Fix it", "fix F1 to F5" or "fix all" approves posting those drafts: don't ask again, also when you only changed a draft's wording or order. A note that only says "agree" on a finding is not the approval of its draft. Ask once when there is no approval, or when the meaning of a draft changed after it.
3. **Check the head.** If the PR has a newer commit than the reviewed one, check each draft on the new head first and say which are already fixed.
4. **Post one review:** `gh api repos/<owner>/<repo>/pulls/<n>/reviews -X POST` with `commit_id` (the reviewed commit), `event: COMMENT`, a short `body`, and `comments[]` (`path`, `line`, `side: RIGHT`). A draft with no line in the diff goes in the `body`.
5. **Record:** each draft "Posted: <link>"; Status `Comments posted`; `issues.md` State `fixing comments` for each posted one; one line in `log.md`.
6. **Hand off to the builder thread,** in the same turn: the PR, the review link, the commit reviewed, one line per comment to fix (`F2: src/app/cart/page.tsx:42, the empty state text`), and the issues {{OWNER_NAME}} said not to fix. Status `Waiting for fixes`.

## Then
Refresh the workflow page: follow `skills/workflow-page/SKILL.md` for this repo (`rules/workflow-files.md`, rule 9). Say in the hand back that the page is updated, with its link.

## Hand back
To {{OWNER_NAME}}: the review link and the number of comments posted.

## Never
Never post a draft {{OWNER_NAME}} did not approve. Never approve, request changes or merge.
