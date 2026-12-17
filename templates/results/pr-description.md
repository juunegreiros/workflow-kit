# How to fill a PR description

The sections are in `.agents/templates/github/pull_request_template.md`. `/kit-setup` puts the same file in the repo as `.github/pull_request_template.md`. Copy its sections, in the same order, and fill them as below. Remove every `<!-- comment -->`. A repo that has its own, different template: use that one, and put this content under its closest headings.

Write for a teammate who has not seen the ticket. Short sentences, and no word that is not explained. Fill it from the final diff (`git diff <base>...HEAD`), not from memory. When a later push changes what the PR does, update the description in the same turn.

## Description
- Start with what a person can do or see now. No file names and no code names here.
- Say what it does not do, when a reader could expect it.
- Nothing changes for a person: say that first, then say who it helps ("Nothing changes on the screen. The next developer ...").
- **Screenshots,** when the change has a screen: before and after, desktop and phone. An agent can't upload images to a PR. Write one line per image, with what it shows and its file name in `reviews/<id>/screenshots/`, and tell {{OWNER_NAME}} in the hand back which images to add. Never link a path that a teammate can't open.

Good: "You can now add an item to the list. It shows at once, and it is still there after a reload."
Bad: "Adds the `addItem` Server Action and wires `revalidatePath`."

## Root cause
Only for a bug fix. Otherwise delete the section, with its heading.
- **The bug:** what a person did, what they saw, and what they should have seen.
- **The root cause:** why it happened, in plain English first, with the file and line after it. Keep asking "why" until the answer is something you can fix. Only a guess: say that it is not proven.
- **The solution:** what changed, and why it removes the cause and not only the symptom. Name another way you tried, when there is one, and why you did not choose it.

Good root cause: "The list was sent as a separate, later piece of the page, and the browser sometimes kept the old one (`app/page.tsx:19`)."
Bad root cause: "The list did not refresh." That is the bug, not its cause.

## Coverage
Every change in behavior comes with a test (`rules/testing.md`). Add the tests before you write this section.
- **The table:** one row per test or group of tests: its file, and the behavior that breaks if someone undoes the change. A bug fix has a test that fails without the fix. Say that you saw it fail.
- **Checked by hand:** what you did in the app, with the screen sizes and the result, as steps a teammate can repeat.
- **Not covered:** each behavior with no test, and why. The repo has no test tool: delete the table, say so here, and list every check under "Checked by hand".
- Write only what you ran. Never write a percentage you did not measure.

Good: "`item-card.test.tsx`: the button does nothing while a save runs, so a double click can't add an item two times."
Bad: "Added unit tests."

## What this PR does
- Every change, one line each: the file or the part, what changed, and why. Mark a file as new or deleted.
- Group the lines by part of the app when there are more than 10.
- Include the changes that are easy to miss: packages, settings, environment variables, text, deleted code.
- Compare the list with `git diff --stat <base>...HEAD`. Each file is in a line, or in a group that a line names.

## The last lines
- The ticket: `Ticket: [<id>](<link>)`, or `Ticket: <id>` in a public repo. No ticket: nothing.
- PRs that must merge first: `Merge first: #7, #8`. None: nothing.
