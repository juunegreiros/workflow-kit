# Documentation

**Principle:** write down what the next person needs, and keep it true.

1. **Every exported function, hook and component** gets a one-line doc comment that says what it does.
2. **Inline comments explain why, not what:** a workaround, a trade-off, an outside limit. Never narrate the code.
3. **No ticket numbers in production code.** They go stale. In a test, a ticket id is fine next to a description of the bug.
4. **No commented-out code.** Git has the history.
5. **Decisions** go in `docs/decisions.md`, newest first: the date, the choice, the reason, what was not chosen.
6. **The README** says how to install, run and test the project, and lists every env variable (names only).
7. **A doc that names something you changed** is updated in the same pull request.
