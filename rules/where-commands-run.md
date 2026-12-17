# Where commands run

**Principle:** code work runs where the repo is cloned and the network reaches GitHub and npm.

## Context you need before reading
- **Session:** one conversation with an agent. It runs on {{OWNER_NAME}}'s computer (Claude Code in a terminal or in the desktop app), or in the cloud (a container with its own clone of the repo).
- **Folder tools:** in a cloud session linked to {{OWNER_NAME}}'s computer, the tools that read and write files in a folder of that computer. They handle files only.

1. **Code work** (clone, worktree, install, checks, commit, push, PR) runs in the session's own clone of the repo. A session on {{OWNER_NAME}}'s computer does everything there, the workflow files too. A cloud session uses the clone in its container.
2. **The folder tools** are for reading the kit and writing the workflow folder (`rules/workflow-files.md`, rule 1). Don't run git, npm or gh through them: they can't reach GitHub or npm, and git needs delete permission in the folder.
3. **No clone in the session?** In a cloud session, attach the repo first (with push access, so drafts can be posted later), then clone. If the repo can't be attached, stop and say so.
4. **A step that must change a file in the computer's repo checkout through the folder tools** (rare): ask for delete permission in that folder first, because git deletes its own lock files.
5. **Check that the folder is the repo {{OWNER_NAME}} means,** before you report on it or change it. Compare the folder name, the remotes (`git remote -v`) and the branch with what {{OWNER_NAME}} and the task say. Something named does not exist there, or does not match: look for other clones in the parent folder, with a similar name or the same first commit (`git rev-list --max-parents=0 HEAD`). Then show each one in one line (path, remotes, branch, kit version) and ask which one. Report nothing else before the answer.
