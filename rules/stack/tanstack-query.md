# Server state with TanStack Query

**Principle:** the browser shows a cached copy of the server's data, and the server always wins.

Applies when the repo uses TanStack Query (`@tanstack/react-query`) or the spec adds it. Read with `code-design.md` R11 and R13.

## Context you need before reading
- **Server state:** data that lives on the server. The browser only holds a copy.
- **Query:** a read, cached under a **query key** (an array such as `["<items>"]`).
- **Mutation:** a change sent to the server (create, move, delete).
- **Invalidate:** mark a cached query as old, so it is read again from the server.
- **Optimistic update:** change the cached copy before the server answers, and put it back if the server refuses.

1. **One provider** in a `"use client"` file (for example `app/providers.tsx`), with the `QueryClient` created once per browser session (`useState(() => new QueryClient())`), wrapped around the app in `app/layout.tsx`.
2. **Query keys live in the feature's constants file** (R10), as a small object: `<FEATURE>_KEYS = { all: ["<items>"] } as const`. Never type a key by hand.
3. **One hook per query or mutation,** in the feature folder (`hooks/use-<items>.ts`, `hooks/use-update-<item>.ts`). Components call the hook; they never call `fetch` (R7). The hook calls the feature's client file, which parses the answer with zod.
4. **Server data is never copied into `useState`.** Read it from the query. Local state is only for the UI (R13).
5. **The first load comes from the server:** the server component reads the data and passes it to the query as `initialData`, or the query fetches on mount. The plan says which. Either way the page shows loading, empty and error states (`react.md`, rule 2).
6. **After each successful mutation, invalidate the queries it affects** (`queryClient.invalidateQueries({ queryKey: <FEATURE>_KEYS.all })`), in `onSettled`, so the cache matches the server.
7. **Optimistic updates** only where the plan asks for them (for example a change the person sees at once). In `onMutate`: cancel the running queries for that key, save the current data, write the new data. In `onError`: put the saved data back, and show the error. In `onSettled`: invalidate. A test covers the rollback.
8. **A mutation in progress** disables its control, so a second click does nothing (`react.md`, rule 3).
