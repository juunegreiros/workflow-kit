# Testing

**Principle:** a test proves what a person can do, and fails when it breaks.

**No test setup in the repo:** adding one needs a yes, so don't. Check by hand (curl, the browser) and list the checks in the build report. `/kit-setup` asks once to add a test runner. An approved spec whose goal is the test setup is that yes: follow "Test setup" in `skills/kit-setup/reference.md`.

0. **What to test first:** the business rules (the service, unit tests), the API's validation and status codes (route tests, `stack/api-routes.md` rule 6), and the critical interactions a person does (component tests). The rest after these.
1. **Test what a person does and sees:** find elements by role and name (`getByRole("button", { name: "Add to cart" })`), not by class or internals.
2. **A form's tests cover its whole behavior:** the first state, each rule's message (one table test with `it.each`), submit with errors, server errors, and what is sent when valid.
3. **A bug fix comes with a test** that fails before the fix and passes after it.
4. **An API call has a test** for success and for each error, with a mocked response.
5. **Every change in behavior has a test,** and the PR's Coverage section says what each test protects. A behavior with no test is named there, with the reason.
6. **The check command passes before every commit:** the repo's `check_command`.
7. Never skip, delete or weaken a test to make it pass.
