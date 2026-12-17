# Host notes

Install only the runtime files from [the staging step](../README.md). Pick one discovery location
per host. Inspect the current host settings first, especially when sharing an account across clients.

| Host | Project pilot | Personal policy |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | Copy selected folders under `.agents/skills/`. | Merge reviewed defaults into the applicable AGENTS.md. |
| [Claude Code](https://code.claude.com/docs/en/skills) | Use `.claude/skills/`. | Merge reviewed preferences into CLAUDE.md. |
| [Antigravity](https://antigravity.google/docs/skills/) | Use the workspace skill directory documented for the installed edition. | Use the host's rules settings. Verify discovery with a fresh conversation. |

T3 Code is an optional client. Check the provider and filesystem actually running the task.
A linked device may have different files or permissions. Treat cross-machine testing as a separate
check. Never assume a reviewer can see uncommitted edits elsewhere.

An explicit independent review needs an available, authorized reviewer. A solo gate can still
evaluate the evidence. Rendered approval needs an actual rendering. Missing capabilities should
lead to a scoped finding or an inconclusive check.

Before replacing a plugin, inventory hooks, reviewer definitions, diagnostics, browser helpers
and commands referenced by projects. Disable it in a test profile first. Rehearse rollback and
check for missing capabilities before changing a daily profile. These skills do not install hooks.
