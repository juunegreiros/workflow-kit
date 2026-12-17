# Review {{TICKET or PR}} - {{TITLE}}

**Agent:** Reviewer
**PR:** {{LINK}} · **Ticket:** {{LINK or "None"}} · **Spec:** {{LINK or "None"}}
**Commit to review:** {{SHORT_SHA}} · **Round:** {{n}}
**Mode:** {{Own PR (post the approved drafts) | Someone else's PR (post nothing)}}

## Focus
{{What to check first, or "None".}}

## Since the last round
{{For a re-review: the commit reviewed last time and what the builder says it fixed. "None" for round 1.}}

## Read first
- `.agents/modes/reviewer.md`, `AGENTS.md` and the rules it lists
- The ticket, the spec, the earlier rounds

## Hand back
- **Answer:** the PR review answer (`results/pr-review.md`), in `workflow-{{REPO}}/reviews/{{TICKET}}/review-v{{n}}.md`
- **Tell:** {{OWNER_NAME}}, with the verdict, the number of issues and what {{OWNER_NAME}} must decide
