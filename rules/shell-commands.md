# Shell commands

**Principle:** in auto mode, a command the tool can't read at a glance stops for approval. Keep commands simple.

1. Read and search with the Read, Grep and Glob tools, not `cat`, `grep` or `find`.
2. One command per call. No `&&` or `;` chains.
3. No `$(...)`. Run the inner command, read the output, use the value in the next call.
4. No `for` or `while` loops and no heredocs. Make several calls, or write the file with the file tool.
5. Pass the path instead of `cd`: `git -C <path> status`, `npm --prefix <path> test`.
6. Use the repo's own scripts (`npm run check`) before ad-hoc commands.

Do: `git -C ../shop-task-3 diff --name-only <remote>/main`
Don't: `cd ../shop-task-3 && for f in $(git diff --name-only); do npx prettier --check $f; done`
