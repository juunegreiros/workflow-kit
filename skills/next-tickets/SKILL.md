---
name: next-tickets
description: Coordinator skill - finds the tickets that are ready to build (unblocked, or with one blocker whose PR is open), and sends each one's spec to a builder. Use when the user says "start the tickets", "send the next tickets", "what's next" or "/next-tickets".
argument-hint: [parent ticket]
disable-model-invocation: true
---

# Send the next tickets to builders

## Input
Optional: a parent ticket, to limit the list.

## Reads
- Linear: the project's open tickets and their blocking relations. Without Linear: the action list of each plan answer (`* - plan.md`) in `specs/`, and every spec there that is in no plan, with its `Blocked by` line.
- The workflow folder's `specs/`: the spec of each ticket and its Status.
- GitHub: the open PRs of the repo and which ticket each belongs to.

## Steps
1. **Cross-reference** each open ticket: its spec (path and Status) and its PR (link and state).
2. **The kit must be on the base branch** (`.agents/` on `<remote>/<base_branch>`, `rules/git-safety.md`) **or on the branch of the open setup PR.** In the second case, every ticket is built on top of that branch. The setup is local only (a setup spec that says `Local only, not pushed`): tickets can be built only on this computer, on top of that branch; say so. With none of these, nothing is ready: say "run `/kit-setup` first". If its `.agents/KIT_VERSION` is older than the kit, and a newer version in the kit's `CHANGELOG.md` does not say `Sync: not needed`, say "run `/kit-sync` and merge it first": builders started in parallel can't sync mid-run.
3. **Ready to build** means: Status `Approved`, no PR yet, and every blocker is merged or has an open PR (a stack: the builder starts on top of the open blocker PRs, `rules/git-safety.md` rule 2). A blocker with no PR yet means waiting. In feature branch mode (the plan's `Work mode`), a ticket is ready when the ticket before it in the plan is committed on the feature branch.
4. For each waiting ticket, list the blockers that have no PR yet.
5. A ticket with no spec, or a spec not `Approved`: not ready. Say so.
6. **Show the list** to {{OWNER_NAME}}: ready, waiting (and on what), missing a spec.
7. **Send each ready ticket** to its own builder thread: the spec path, "read `.agents/modes/builder.md`, then run `/build <id>`", and the stack base branch if any. In feature branch mode, send the tickets of one plan to one builder, one at a time, in the plan's order.
8. Set each sent spec's Status to `Building`.

## Then
Refresh the workflow page: follow `skills/workflow-page/SKILL.md` for this repo (`rules/workflow-files.md`, rule 9). Say in the hand back that the page is updated, with its link.

## Hand back
The list of tickets sent, with their builder threads, and what waits on what.

## Never
Never start a ticket that is not ready. Never build it yourself.
