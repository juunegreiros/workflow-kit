# Security

**Principle:** no change opens a hole or leaks a secret.

1. **Secrets** live only in `.env.local` (or the host's secret settings). Never in the code, the history, a log, a PR or a ticket. `.env.example` lists the names with fake values.
2. **Nothing secret reaches the browser.** No secret in a `NEXT_PUBLIC_` variable. A file that reads a secret starts with `import "server-only"`.
3. **The server validates every input** it receives: type, length, allowed values. Use a schema (for example Zod).
4. **Output:** user text is never written as raw HTML. Errors shown to people carry no stack trace or internal detail.
5. **Authorization is checked on the server,** never only in the page.
6. **Dependencies:** a new package needs a reason in the PR. Pin the version the lock file chose.
7. **Never invent a secret** or a placeholder that looks real. Ask for it.
