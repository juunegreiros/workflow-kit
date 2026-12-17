# Change scope

**Principle:** the smallest diff that fully solves the ticket, and nothing more.

1. If the ticket doesn't need a change, don't make it.
2. No drive-by renames, refactors or reformatting. A cleanup you notice becomes its own ticket.
3. Keep existing behavior and exported types unless changing them is the ticket.
4. Extend through small seams: a new parameter, a new entry in a lookup table, a new branch.
5. **Only what is needed now.** No option, prop, flag, file or dependency that the ticket's behavior doesn't use. What a later ticket needs comes with that ticket. The exception: a shared file the plan's "Where the code lives" gives to the first ticket that starts (for example a constants file) holds what the plan lists for it.
6. Refactoring the code you are already changing is fine: removing the duplication you just added, simplifying the path you touch.
7. **No throwaway code.** Don't write code that the next ticket will remove or replace. Build the final shape now, even when the ticket uses only part of it, and update the next ticket's spec to match.

Do: add one optional parameter to the existing function.
Don't: rewrite the function and its callers to add one option.
