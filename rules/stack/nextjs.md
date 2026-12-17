# Next.js

1. **Server components by default.** Add `"use client"` only to a component with state, an effect or a browser event, and keep it as small as possible. One exception: `@toraline.tech/ui` (rule 8).
2. **Fetch data on the server** (in a server component or a route handler), not in an effect. With TanStack Query, the server component passes it to the query as `initialData` (`tanstack-query.md`, rule 5).
3. **The app's own API** uses route handlers (`app/api/<name>/route.ts`), one exported function per method (`GET`, `POST`).
4. **A file that reads a secret** starts with `import "server-only"`.
5. **Env variables:** server-only ones have no prefix. `NEXT_PUBLIC_` only for values that are safe for anyone to see.
6. Use `loading.tsx`, `error.tsx` and `not-found.tsx` for route states.
7. **A server component passes only Server Actions** (or data) to a client component's function props. A plain function can't cross that line.
8. **Import `@toraline.tech/ui` only in files with `"use client"`,** for example a small component of the app that a server component renders. The library has one entry point, so an import in a server component sends all its client components to the browser. Measured with 0.4.0 and Next.js 15.5: 103 kB without it, 194 kB with one `Button` in a server component, 113 kB in a client file. Data still loads on the server and goes in as props. Compare the `next build` route table before and after. Remove this rule when the library has one entry point per component.
