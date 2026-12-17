# Reuse first

**Principle:** before writing anything, find how the codebase already solves it.

1. Search for an existing hook, helper, component, type or pattern that does the job: shared folders first, then the feature's own folder.
2. Use what exists. Don't write an ad-hoc alternative next to it.
3. If what exists almost fits, extend it with a small change (a parameter, a variant) instead of copying it.
4. Say what you found, with file and line, in the spec or the answer. If you found nothing, say what you searched.
5. The library first: use the repo's component library before writing your own markup. List its components (`ls node_modules/<lib>/dist`), read the doc comment of every close match, and follow each "see X" pointer.

Do: "Formatting uses `formatPrice` from `src/lib/money.ts:5`, already used by the cart."
Don't: a new `toFixed(2)` in the component.
