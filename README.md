# Workflow kit

One way to build software with AI agents, written down once and reused in every repository.

You decide three times per ticket: you approve the plan, you decide on each review issue, and you test and merge. Agents do the rest.

## Context you need before reading

- **Agent:** an AI assistant that reads these files and does the work. The kit is written for Claude Code.
- **Session:** one conversation with an agent.
- **Ticket:** one small piece of work that ends in one pull request (PR).
- **Spec:** a file that says what a ticket must deliver. An agent builds only from a spec you approved.
- **Work mode:** the role an agent has in a session. The kit has 6: planner, builder, reviewer, designer, debugger and coordinator.
- **Coordinator:** the session you talk to about the whole project. It tells you what is ready and starts the other roles. With one session only, that session does each role in turn.
- **Skill:** a file of steps an agent follows when you type its command, for example `/build`.
- **Profile:** a table in your repository's `AGENTS.md` with your values: your name, the check command, the base branch, and so on. `/kit-setup` writes it.
- **Workflow folder:** a folder outside your repository that holds the specs and reviews of that repository. The default is `~/code/workflow/workflow-<repo>/`.
- **Workflow page:** one web page per repository, built from the workflow folder. It shows the tickets, what blocks what, and each review.

## What you need

| Tool | Why |
|---|---|
| [Claude Code](https://code.claude.com/docs) | Runs the agents and the skills |
| git | Branches and worktrees |
| GitHub CLI (`gh`), signed in with `gh auth login` | Opens PRs and reads them |
| Python 3.9 or newer | Builds the workflow page |
| Node.js and npm | Runs your repository's checks |

Optional: a Linear connection in Claude. Without Linear, a ticket is its spec file, with ids `TASK-1`, `TASK-2` and so on.

**Supported stack:** the general rules work in any repository. The stack rules, the test setup and the style setup are for Next.js, React and TypeScript with npm.

## Install

The skills read the kit from `~/code/workflow-kit`. Clone it to that exact place.

1. Clone the kit:

```bash
git clone https://github.com/juunegreiros/workflow-kit.git ~/code/workflow-kit
```

2. Create the skills folder of Claude Code, if you don't have it:

```bash
mkdir -p ~/.claude/skills
```

3. Link the setup skill, so `/kit-setup` exists before any repository has the kit:

```bash
ln -s ~/code/workflow-kit/skills/kit-setup ~/.claude/skills/kit-setup
```

4. Link the update skill:

```bash
ln -s ~/code/workflow-kit/skills/kit-sync ~/.claude/skills/kit-sync
```

## Set up your first repository

1. Open Claude Code in your repository's folder.
2. Type `/kit-setup` and the path of the repository, for example `/kit-setup ~/code/my-app`.
3. Answer its questions in one message: your name and email for commits, the ticket prefix, the Linear project or `None`, the language, and your skill level.
4. Review the pull request it opens, and merge it.

After the setup, your repository has:

- `.agents/`: a copy of the kit (rules, modes, skills, templates), with your name filled in.
- `.claude/skills/`: links, so every skill is a command in that repository.
- `AGENTS.md`: your profile, and what is special about the repository.
- `CLAUDE.md`: one line that makes Claude Code read `AGENTS.md`.
- `.github/pull_request_template.md`: the PR sections.

It also creates the workflow folder and the workflow page.

## One ticket, step by step

| Step | You type | Who works | What you do |
|---|---|---|---|
| 1 | `/plan <your idea>` | Planner | Answer its questions. Approve the model, then the list of tickets |
| 2 | `/next-tickets` | Coordinator | Read which tickets are ready |
| 3 | `/build <ticket id>` | Builder | Nothing. It ends with an open PR |
| 4 | `/review-pr <ticket id>` | Reviewer | Read the review. Decide on each issue |
| 5 | `/post-review <ticket id>` | Reviewer | Nothing. It posts the comments you approved |
| 6 | `/fix-pr <ticket id>` | Builder | Nothing. It pushes one fix commit |
| 7 | `/review-pr <ticket id>` | Reviewer | Read the result of the re-review |
| 8 | | You | Test the change and merge the PR |
| 9 | `/close-ticket <ticket id>` | Coordinator | Read which tickets are now ready |

Other skills:

- `/bug-bash`: you test the app and send what you find. Each finding becomes a ticket and a PR.
- `/continue-ticket <ticket id>`: says where a stopped ticket stands and what is left.
- `/workflow-page <repo>`: rebuilds the workflow page.
- `/kit-sync <repo path>`: updates a repository's `.agents/` copy after the kit changes.

**Work modes for branches.** The default is one worktree, one branch and one PR per ticket. In the feature branch mode, a whole feature has one branch named after the parent ticket, one commit per ticket, and one PR that is opened as a draft with the first commit. You choose the mode in the plan.

## Where it runs

- **On your computer:** Claude Code in a terminal or in the desktop app. One session does everything: the code, the workflow folder and the page.
- **In the cloud:** a cloud session has its own clone of the repository in a container. It reads the kit from the repository's `.agents/` copy. When it is linked to your computer, it writes the workflow folder there through its folder tools.
- **Several sessions at once:** one coordinator, and one builder or reviewer session per ticket. The skills call these "threads".
- **The workflow page** is published as a Claude artifact, which is a private web page in Claude. A session that cannot publish builds `page/index.html` in the workflow folder, and you open it in a browser. The page loads its fonts and 2 scripts from the internet.

## What is in the kit

| Path | Holds |
|---|---|
| `AGENTS.md` | The list of rules every agent reads |
| `rules/` | 16 general rules: communication, git safety, code design, testing, security and more |
| `rules/stack/` | 6 rules for Next.js, React, TypeScript, API routes, API calls and TanStack Query |
| `modes/` | The 6 work modes, each in 6 lines |
| `skills/` | The 12 skills |
| `templates/specs/` | What you or a planner hand to an agent: default, bug, plan, PR review |
| `templates/results/` | What an agent hands back: default, plan, PR review, PR description |
| `templates/github/` | The PR template |
| `VERSION`, `CHANGELOG.md` | The kit's version and what each version changed |

## Defaults you can change

- **The component library.** When a repository has none, `/kit-setup` proposes `@toraline.tech/ui`. Name another library and it uses that one. It is the profile's `ui_library`.
- **The workflow folder.** It is the profile's `workflow_folder`.
- **The language** agents write in for people. It is the profile's `output_language`.

## Problems with the kit

Log a problem in `feedback/<your repository>.md`, in your clone of the kit: what happened, where in the kit, and a suggested fix. See `feedback/README.md`. These files stay on your computer; git ignores them.
