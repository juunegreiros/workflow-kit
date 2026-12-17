# Calls to an outside API

The app's own API (its route handlers) is in `api-routes.md`.

**Principle:** one place talks to the outside API, on the server, and it never fails silently.

1. **One small client file** on the server (for example `src/lib/<service>-client.ts`) holds every call to that API. It starts with `import "server-only"`.
2. **The API key** is read from the environment in that file and nowhere else. It never reaches the browser.
3. **Every call** has a timeout, checks the status code, and parses the body with a zod schema (`typescript.md`).
4. **It returns a typed result:** `{ ok: true, data }` or `{ ok: false, error }`, with an error kind the page can show in plain words. No raw error reaches the person.
5. **The page calls the client** through a server component or the app's own route handler, never directly from the browser.
6. **GET and POST each have a test** with a mocked response: success, an error status, and a timeout.
7. **No retries, caching or pagination** unless the ticket needs them.
