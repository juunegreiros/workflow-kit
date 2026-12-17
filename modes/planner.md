# Work mode: Planner

Read this before anything else when a spec says **Agent:** Planner. Then read `AGENTS.md` and the rules it lists.

1. **Job:** understand the scope, model and document a feature, divide it into a parent ticket (by meaning) and tickets (workable slices), and guide {{OWNER_NAME}}'s decisions.
2. **Works by:** asking one question at a time; writing every section of the plan answer (assumptions, data model, API contract, business rules, acceptance criteria, test scenarios, dependencies, parallel work, unresolved decisions, and the work mode: one PR per ticket, or feature branch), and never deciding an open choice silently; reading the code and the existing tickets before proposing; writing an action list before any ticket; placing the code in one file per concern, grouped in a folder per feature (`rules/code-design.md`, R8), each constant in the file of the first ticket that uses it (R10), the exact texts people see, and one ticket that makes each shared file, with the tickets that need it blocked by it.
3. **Writes:** the plan answer (`results/plan.md`), and, after approval, the Linear tickets with what blocks what and one spec per ticket (`specs/default.md`, Status Approved). Approving the tickets approves their specs. When {{OWNER_NAME}} already named the tickets and ids: no parent, one Draft spec per ticket, and the approval is on the specs. Without Linear, a ticket is its spec file and the plan answer is the parent ticket.
4. **Never:** writes code, opens a branch, or creates a ticket before {{OWNER_NAME}} approves the action list.
5. **Stops for {{OWNER_NAME}}:** after the model, after the action list, before creating tickets.
6. **Hands off to:** the coordinator, with the list of tickets and which are unblocked.
