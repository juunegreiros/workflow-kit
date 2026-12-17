# TypeScript

1. `strict` is on. Don't turn a check off.
2. No `any`. Use `unknown` and narrow it.
3. `satisfies` and `as const` before a cast (`code-design.md`, R5).
4. The type of an API response is written once, next to its client, and reused.
5. Prefer a union of string values over several booleans. Build the union from a constant in the feature's `constants.ts` (`code-design.md`, R10), and use the constant, never the bare string, in the code.
6. **Validation uses zod.** Every input from outside (a request body, a form, env values, an API answer) is checked with a zod schema in the feature folder (`lib/<feature>/schema.ts`), with the limits and messages from the constants file (`code-design.md`, R10). Types come from the schema with `z.infer`. A repo without zod adds it in the first ticket that validates input.
