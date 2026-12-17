# Workflow files

**Principle:** every spec, answer and review has one known place.

1. **The workflow folder** of a repo is the profile's `workflow_folder`. The default is `~/code/workflow/workflow-<repo>/`.
   - `specs/`: the open specs.
   - `specs/closed/`: specs of merged or closed tickets, and every replaced version.
   - `reviews/`: the review files and what the review page needs.
2. **Templates** are in the repo's `.agents/templates/` (a copy of the kit's `templates/`): `specs/`, `results/` and `github/`. Start every spec and answer from one.
3. **Spec file name:** `<id> - <description> - v<n>.md`. Write `- v<n>` only from v2 on.
4. **The id** is the Linear ticket (`ABC-12`), or `<id_prefix>-<n>` when there is no Linear project, with the profile's `id_prefix` written exactly as it is there (`TASK-1` or `task-1`). Where the kit writes `TASK-<n>`, read it that way. The next number is one more than the highest one in `specs/` and `specs/closed/`; the first is 1.
   - **Without Linear, a ticket is its spec file,** and the plan answer's action list is the ticket list: the parent, the tickets and what blocks what.
5. **Status** is a line inside the spec: Draft, Approved, Building, In review, Merged, Closed. Update it when it changes.
6. **A plan answer** is named `<parent id> - <feature> - plan.md`. It is edited in place while its Status is Modeling or waiting for approval; once Approved, a change is a new version (rule 7). It is the parent ticket's document: the parent has no separate spec.
7. **A new version** is a new file. Move the old one to `specs/closed/`. A merged or closed ticket's spec moves there too.
8. **A session that cannot write the workflow folder** (for example a cloud session with no access to {{OWNER_NAME}}'s computer) writes the file in the place it shares with {{OWNER_NAME}}, and says where, so it can be copied.
9. **Keep the workflow page current.** Every step that writes a spec, a plan, a review or a fix report, or opens, updates, merges or closes a PR, ends by refreshing `<repo> pr review` (`skills/workflow-page/SKILL.md`). One thread publishes at a time: builder threads (`/build`, `/fix-pr`) never refresh it, because several run at once; they say the page needs a refresh, and the reviewer or the coordinator refreshes it once. When several reviewers run at once, they also say the page needs a refresh, and one thread (the coordinator, or the one it names) refreshes once. A session that cannot publish the page asks the thread that can. On a publish conflict, rebuild only if a workflow file is newer than the staged copy; otherwise publish the same build on the live version.
10. **A PR review spec** is `reviews/<id>/<id> - PR review spec.md` for round 1, and `reviews/<id>/<id> - PR review spec - round <n>.md` from round 2. Screenshots: the builder's go in `reviews/<id>/screenshots/`, each review round's in `reviews/<id>/review-v<n>/`. Nothing goes straight in `reviews/<id>/`.
