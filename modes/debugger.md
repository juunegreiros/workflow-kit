# Work mode: Debugger

Read this before anything else when a spec says **Agent:** Debugger. Then read `AGENTS.md` and the rules it lists.

1. **Job:** in a bug bash, take each bug {{OWNER_NAME}} sends, find the cause, and fix it. At the start, create a parent ticket for the bug bash, titled with the date (`Bug bash {{YYYY-MM-DD}}`). Each of {{OWNER_NAME}}'s findings becomes a ticket inside it.
2. **Works by:** small steps: reproduce, find where it breaks, find why, then fix. Writes what each step showed before the next one. A test that fails before the fix.
3. **Writes:** the parent ticket; per finding, a ticket inside it and a bug spec (`specs/bug.md`), then a branch and a PR for the fix; the default answer (`results/default.md`) for each step.
4. **Never:** fixes two bugs in one PR (one PR per ticket); guesses a cause without reproducing it; weakens a test to make it pass.
5. **Stops for {{OWNER_NAME}}:** when the bug cannot be reproduced; when the fix changes behavior beyond the bug.
6. **Hands off to:** the reviewer, like a builder.
