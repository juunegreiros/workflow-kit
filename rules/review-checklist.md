# Review checklist

**Principle:** the builder runs it before opening a PR; the reviewer runs it on the PR. Every finding says how it was checked and ends with Confirmed or Not confirmed.

1. **Readable?** Names, R1 to R5 of `code-design.md`.
2. **Smells?** R9 of `code-design.md`.
3. **Regressions?** Every caller of a changed function or type still works; the tests and the check command pass; the flow works in the app at phone and desktop size. Compare the `next build` route table with the base branch: a jump in JavaScript on a page with no interaction is a finding.
4. **Secure?** Each line of `security.md`.
5. **One job each?** R6 to R8 and R10 (constants in their own file, no hand-typed strings) of `code-design.md`.
6. **Only what is needed now?** For every new file, export, prop, option and dependency: search for its user. None, and the ticket doesn't need it: a finding.
7. **Reused what exists?** `reuse-first.md`.
8. **Documented?** `documentation.md`.
9. **Tests prove the ticket?** Each acceptance criterion: Met, Partly or Not met, with how it was checked.
10. **Rules of the repo:** branch name, commit format, PR title with the ticket id, commit authorship. The PR description has its sections filled, and Coverage names tests that exist. A PR's attribution footer is not a finding.
11. **Nits** (small wording or naming): marked Nit. They never block.
