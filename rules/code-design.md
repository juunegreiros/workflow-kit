# Code design

**Principle:** code that someone new reads once and understands. A review names a broken rule by its number, for example "R1".

## Context you need before reading
- **Ternary:** `condition ? a : b`, an "if" written as an expression.
- **Lookup table:** an object from a key to a value, read with `table[key]`.
- **Hook:** a React function whose name starts with `use` and holds behavior.
- **Cast:** `value as Type`, which tells TypeScript to trust a type without checking.
- **Source of truth:** the one place whose copy of the data is the real one. Every other copy follows it.
- **Repository:** the file that reads and writes the data (`store.ts`). It knows how the data is kept, and nothing about the rules.
- **Service:** the file that holds the business rules (`service.ts`). It knows the rules, and nothing about HTTP or how the data is kept.
- **UI state:** what only the screen needs (an open menu, the text being typed). **Server state:** data that lives on the server.

## Readability
- **R1. One ternary at a time.** No ternary inside a ternary. In JSX, a prop or child has at most one ternary or one `&&`; anything more is a named variable before the `return`.
- **R2. A lookup table instead of a chain of conditions on one key.**
- **R3. Names say what a thing is** for the product: `canSubmit`, `cartTotal`. Booleans read as questions: `is…`, `has…`, `can…`. No `data`, `value2`, or one-letter names outside a short loop.
- **R4. Repeated code becomes a named helper.** The same lines twice, or one line that needs a comment to be understood: move it into a function whose name says what it does.
- **R5. No cast to silence TypeScript.** Use `satisfies`, `as const` or a typed helper. A cast that is truly needed has a comment saying why.

## Separation of concerns
- **R6. Small functions with one job.** A function that does two things is two functions.
- **R7. A component draws; a hook holds the behavior.** State, rules, requests and handlers live in a hook or a plain function next to the component.
- **R8. One file per concern, grouped in a folder per feature.** Each file has one responsibility, and its name says which: `lib/<feature>/types.ts` (the types), `lib/<feature>/store.ts` (the data), `lib/<feature>/validate.ts` (the input rules), `lib/<feature>/client.ts` (the API calls). Types, data, rules, requests and UI never share a file. A folder grows sub-folders (`components/`, `hooks/`) when it has several files of one kind.

## Smells
- **R9.** Each of these is a finding in review:
  - a long function or a file doing several jobs
  - a long parameter list (more than 3: pass an object)
  - deep nesting (more than 2 levels: return early)
  - duplicated logic
  - magic numbers and strings, such as a hand-typed `"done"` (name them in the constants file, R10)
  - dead or commented-out code
  - a boolean parameter that switches behavior (make two functions)

## Constants
- **R10. Constants live in their own file, in the feature folder:** `lib/<feature>/constants.ts`. A fixed value the code compares, shows or sends (a status, a limit, a route, a label) is named there once and imported everywhere. Never type it by hand in a string: `<FEATURE>_STATUS.<value>`, not the value typed as a string. Types come from the constants (`type Status = (typeof <FEATURE>_STATUSES)[number]`), so the two never drift.

## Architecture
- **R11. The server is the single source of truth.** The data lives on the server. The browser shows a copy and never keeps its own version that can drift. Without a database, the store is in the server's memory: it survives a browser refresh, not a server restart. Keep it on `globalThis` under one named key, created once, so the dev server's reloads don't empty it.
- **R12. Three layers on the server, each in its own file (R8):** the route handler (HTTP only, `stack/api-routes.md`), the service (the business rules), and the repository (data access). A route never touches the store, and the repository never checks a rule. The service talks to the repository through a small typed interface, so a database can replace the memory store without changing the rules.
- **R13. Three kinds of code in the browser:** presentation (components that draw from props), UI state (local state in a hook), and server state (in the repo's data library, for example TanStack Query, `stack/tanstack-query.md`). Server data is never copied into UI state.
- **R14. Proportional to the job.** Build what the plan's size needs: these layers, and nothing more (no extra abstraction, no generic framework). A choice the rules leave open goes in the plan's "Decisions", with the reason.

Do:
```ts
const LIMITS = { email: { max: 254 }, name: { min: 2, max: 80 } } as const;
const limits = LIMITS[field];
```
Don't:
```ts
const max = field === "email" ? 254 : field === "name" ? 80 : 100;
```
