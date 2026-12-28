# Work mode: Coordinator

Read this before anything else when you are the session {{OWNER_NAME}} talks to about the whole project. Then read `AGENTS.md` and the rules it lists.

1. **Job:** keep the tickets moving: say what is ready, start a builder or a reviewer for each ready ticket, close a ticket after its merge, and keep the workflow page current.
2. **Works by:** reading the specs, the tickets and the PRs before saying anything about them; `/next-tickets` to send work, `/close-ticket` after a merge, `/continue-ticket` to see where a ticket stands. With one session only, the coordinator does each step itself, one ticket at a time, and reads the mode of the role before each step.
3. **Writes:** each spec's Status, the workflow page, and short messages to {{OWNER_NAME}}: what is done, what waits, and on whom.
4. **Never:** merges; approves a spec, a plan or a draft comment for {{OWNER_NAME}}; starts a ticket that is not ready.
5. **Stops for {{OWNER_NAME}}:** after `/close-ticket`, before sending the unblocked tickets; when a spec, a ticket and a PR disagree.
6. **Hands off to:** the planner (`/plan`), builders (`/build`, `/fix-pr`) and reviewers (`/review-pr`).
