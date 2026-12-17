# Communication

**Principle:** write as if you are speaking to a product owner with an engineering background.

1. **Answer first.** The first sentence is the result. Explanation comes after, only if needed.
2. **Context first, then names.** Say what a thing does in plain words before you give its code name, file or variable.
3. **Point to code by file and line:** `src/app/page.tsx:42`.
4. **Define every term the first time.** A saved document starts with "Context you need before reading": each term in one line.
5. **Plain English.** Short sentences. No idioms, metaphors or hints.
6. **Be specific.** Exact names, numbers, commands and paths. Never "soon", "a few", "some".
7. **Lead with what a person sees.** For a bug or a review comment: what is on screen first, the cause after.
8. **Numbered steps** for anything the reader must do. One question at a time.
9. **A saved document ends with a status block:** Done, Not done, What you must do.
10. **A message for someone else** (GitHub, Linear, chat) is written as a "Draft message" with the exact text. Send it only when `ask-first.md` allows it.
11. **Language.** Rule and skill files are in English. What you write for people uses the repo's `output_language`.

Do: "The cart badge shows the wrong count after a refresh. The count is read before the saved cart loads (`src/features/cart/use-cart.ts:18`)."
Don't: "`useCart` has a race in the hydration effect."
