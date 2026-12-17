# Principles

Every other rule file expands one of these.

1. **Readable.** Someone new reads the code once and understands it. See `code-design.md`.
2. **No code smells.** See `code-design.md`, "Smells".
3. **No regression, no security hole.** Every change checks what it could break. See `verify.md`, `security.md`, `testing.md`.
4. **Separation of concerns.** Each function, hook and component has one job and stays small. See `code-design.md`.
5. **No overengineering.** Easy to change, but no code for a case we don't have yet. See `change-scope.md`.
6. **Documented and clear.** Decisions, exported functions and how to run things are written down. See `documentation.md`.
7. **Plain English, with context first.** See `communication.md`.
