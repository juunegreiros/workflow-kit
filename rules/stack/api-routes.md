# The app's own API

**Principle:** every route answers the same way, so the browser code and the tests never guess.

Read with `code-design.md` R11 to R13. Calls to an outside API are in `api-calls.md`.

## Context you need before reading
- **Route handler:** a Next.js file `app/api/<name>/route.ts` that exports one function per HTTP method (`nextjs.md`, rule 3).
- **REST:** one URL per resource (`/api/<items>`, `/api/<items>/:id`), and the HTTP method says what happens: `GET` reads, `POST` creates, `PATCH` changes part of it, `DELETE` removes it.
- **Status code:** the number in the answer that says how the request went (`201` created, `404` not found).

1. **A route handler only does HTTP.** It reads the request, validates its shape with the feature's zod schema (`typescript.md`, rule 6), calls the service, and turns the result into a response. No business rule and no store access in it (R12).
2. **One success shape and one error shape,** written once in a shared file (for example `lib/api/responses.ts`) and used by every route:
   - Success: the resource or the list itself, as JSON. `DELETE` answers `204` with no body.
   - Error: `{ "error": { "code": "<CONSTANT>", "message": "<plain words>", "fields": { "<field>": "<message>" } } }`. `fields` only for a validation error. `code` comes from the constants file (R10), so the browser compares codes, never messages.
3. **Status codes:**

   | Case | Code |
   |---|---|
   | Read | `200` |
   | Created | `201`, with the new resource |
   | Changed | `200`, with the changed resource |
   | Deleted | `204` |
   | Body is not JSON, or fails the schema | `400` |
   | Valid shape, but a business rule refuses it (for example a change of state that is not allowed) | `422` |
   | The id does not exist | `404` |
   | Anything else | `500`, with a generic message. The detail goes to the server log, never to the answer |

4. **The server is the judge.** Every rule the form checks is checked again on the server. The browser's check is only for a faster message.
5. **The API contract is written before the code:** the plan or the spec lists each route with its method, path, body, success answer and errors. A route that differs from the contract is a finding.
6. **Tests per route:** success, each validation error, the not-found case, and each business rule refusal, with the status code and the body (`testing.md`).
