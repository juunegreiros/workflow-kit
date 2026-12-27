# {{TICKET}}: {{TITLE}} (round {{n}})

{{Only when needed: **Now:** one line, what is fixed or posted and who must do what next.}}

**PR:** {{LINK}} · **Ticket:** {{LINK}} · **Commit reviewed:** {{SHORT_SHA}}
**Status:** {{Waiting for your notes | Drafts waiting for your approval | Comments posted | Waiting for fixes | Done}}
**Verdict:** {{Approve | Approve with comments | Request changes}}. {{One sentence why.}}
**Checks:** {{check command and CI result on this commit}}

## Issues
| ID | Issue | From | Decision | State |
|---|---|---|---|---|
| F1 | {{short name, the same words as the F1 heading below}} | {{pr-reviewer / notes / other comments}} | {{waiting decision / fix in this pr / closed}} | {{reviewing / waiting review from {{OWNER_NAME}} / wait decision from {{OWNER_NAME}} / drafting comments / fixing comments / re-reviewing / ready to merge / closed}} |

### F1: {{the same short name as in the table}}
**File:** `{{path/to/file.tsx:42}}` · **Effort:** {{1 | 2 | 3 | 5 | 8 | 13}} · **Blocker:** {{Yes | No}}

#### Description
{{In plain English: what is wrong, and who it hurts.}}

#### Real-world scenario
{{Only when it helps: a person, what they do, what they see. Otherwise leave this part out.}}

#### What is happening in the code
{{Plain English first; the code name in brackets, as the explanation. End with "How I checked: ..." and what is not proven.}}

#### The fix
**Option A: {{name}} (recommended).** {{What it changes and what a person sees after it, in plain English. What it costs. Tested or not, with the result.}}

Before:
```tsx
{{the code now}}
```
After:
```tsx
{{the code with the fix}}
```

**Option B: {{name}}.** {{The same parts. Leave it out when there is only one way.}}

{{When there is a choice: "You decide between A and B."}}

#### Draft comment
{{The comment for option A, exactly as it will be posted. Or "None", with the reason.}}

## Draft comments
{{Only the text that opens the posted review (its body). Each issue's comment is in its own "Draft comment" part.}}

## Context
### Context you need before reading
{{Plain English only. A list: every product word, acronym, tool and idea the reader needs, one line each.}}

### What this PR does
{{Plain English: what a person can do now that they could not do before, and what it does not change.}}

### How the new flow works
{{Numbered steps, from what the person does to what they see at the end.}}

{{Then any other sections that help, for example "### Good stuff" or "### Files".}}

## Learnings
### Topics in this PR
{{Every tool, language feature, concept and pattern the PR uses, also when nothing is wrong with it. In the order to learn them. How to find them all: `reference.md`, "The Learnings tab".}}

| # | Topic | Kind | Where | Learn first |
|---|---|---|---|---|
| 1 | {{name}} | {{tool / language / concept / pattern}} | `{{path/to/file.ts:12}}` | {{topic numbers, or "Nothing"}} |

### Topics explained

#### 1. {{the same name as in the table}}
- **What it is:** {{plain English, for someone who has never seen it}}
- **Why this PR uses it:** {{the problem it solves here}}
- **What else could do it:** {{the closest alternative, and the trade-off. "Nothing else" when there is no real choice}}
- **In this PR:** {{file and line, the code, and what each line of it does}}
- **Common mistake:** {{what people get wrong, and what happens then}}
- **Read more:** {{a link to the official docs, opened and checked}}

### Lessons from the review
{{One line per lesson from an issue: the issue id, the pattern to follow, the antipattern to avoid. "None" when there are no issues.}}

## Screenshots
{{Only for tickets with screens, taken on the reviewed commit and saved in `review-v<n>/`. Link each one as an image, `![what it shows](review-v<n>/file.png)`, with one line on what to look at. The page also shows any image in that folder the text doesn't link. Otherwise "None".}}

## History
{{Since the last round. {{OWNER_NAME}}'s notes, quoted with the date.}}

## Other
{{Acceptance criteria, the checklist, other PRs, answers to {{OWNER_NAME}}'s side questions, what was not tested. Or "None".}}
