# Installation

Use Git and Python 3.10+ on Windows, macOS or Linux. Clone this repository into a
permanent folder outside your project, or reuse your existing checkout. Run commands from
that folder on the machine running the agent.

Choose the agent running the session, even when using a client like T3 Code. Use
`--agents codex`, `--agents claude`, `--agents antigravity` or `--agents cursor`.
Ask which agent only if the session is ambiguous. The examples install for Codex.
Omit `--agents codex` to install for all four. To add the optional
[manual commands](#manual-commands), include `--with-manual` on install or
select a specific command with `--manual <name>` (`--with-deep-init` is a shortcut for Deep Init).

**Windows (PowerShell or Command Prompt)**

```powershell
py -3 agent-toolkit install --agents codex --dry-run
py -3 agent-toolkit install --agents codex
py -3 agent-toolkit status
```

If Python is on your PATH, `python agent-toolkit` works too. For any command below, replace
`./agent-toolkit` with `py -3 agent-toolkit` on Windows.

**macOS and Linux**

```sh
./agent-toolkit install --agents codex --dry-run
./agent-toolkit install --agents codex
./agent-toolkit status
```

Installation defaults to the eight everyday skills, with personal instructions left alone. To select a
subset, use e.g. `./agent-toolkit install --agents codex claude --skills research optimize`.
You can also change your selection in place later with `update` flags (`--with-manual`, `--manual`,
`--no-manual`, `--agents`, `--skills`, `--all-skills`, `--instructions`, `--no-instructions`).

| Harness | Global skills | Optional personal policy |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills/` | `$CODEX_HOME/AGENTS.md`, defaulting to `~/.codex/AGENTS.md` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | `~/.claude/CLAUDE.md` |
| [Antigravity](https://antigravity.google/docs/skills/) | `~/.gemini/config/skills/` (plus `~/.agents/skills/` for cross-agent sharing) | `~/.gemini/config/AGENTS.md` |
| [Cursor](https://cursor.com/docs/skills) | `~/.agents/skills/` | Manually merge preferences in [User Rules](https://cursor.com/docs/rules) |

Windows installs managed copies without administrator rights, Developer Mode or a Unix shell.
On macOS and Linux the manager links to one shared copy by default. Use `install --copy` to
choose copies instead. Updates preserve this choice and refresh all managed destinations.

Here `~` means your user profile, typically `%USERPROFILE%` on Windows. If a skill is missing
in a fresh session, check for same-name overrides in host-specific folders. Windows and WSL2
have separate home directories (`%USERPROFILE%` vs. `/home/<user>`), so run `install` and
`update` separately in each environment you use. If you configure a secondary Codex profile
with a separate `homePath` (outside `$CODEX_HOME`), keep its `AGENTS.md` synced separately.

### Personal instructions and existing files

Review [James's preferences](instructions/AGENTS.md) before adding `--instructions` to install.
For a customized policy, merge the desired sections manually instead. Cursor User Rules are
always manual.

With Antigravity selected, `--instructions` also manages `~/.agents/AGENTS.md` and the
global instructions of initialized local T3 Code Antigravity profiles. Run `update`
after adding a profile. Updates automatically adopt existing profile `AGENTS.md` files whose
contents or link target already match the managed policy, and preserve genuinely customized
files untouched. Start a fresh conversation to check discovery. Antigravity CLI and T3 Code
scan `~/.gemini/config/skills/` globally (`.agents/skills/` is workspace-scoped), so the
installer registers each selected skill there as a per-skill entry rather than linking the
whole directory.

If any host-private skills folder (`~/.gemini/config/skills`, `~/.codex/skills`, `~/.claude/skills`
or `~/.cursor/skills`) is itself a symlink or Windows junction pointing to `~/.agents/skills`,
replace that folder link with a real directory before installing or updating so manual commands
never leak into shared discovery and third-party installers do not collide.

If any destination is occupied, installation stops before changing your files. Preview the
same options with `--dry-run`. Only use `--replace` if you want **all listed conflicts** moved
aside and replaced. Existing settings at those paths will be inactive until restored. Backups
and installation state live under `~/.local/share/agent-toolkit/`.

## Update or remove

```sh
./agent-toolkit update       # fast-forward a clean main from origin and sync managed skills
./agent-toolkit status       # check installed files and links against the installation record
./agent-toolkit uninstall    # remove managed links and restore backed-up paths
```

Each `update` re-executes the updated installer automatically if `git pull` changed `agent-toolkit`
itself, so new migrations run immediately in one pass. `update` adds new default skills and removes
retired ones when following defaults; installs made with `--skills` stay limited to the selected
skills unless you pass `--all-skills` or a new `--skills` list. Installs made with `--with-manual`
(or older installs that enabled the full manual catalog at that revision) also sync added and
retired manual commands; explicit `--manual` or `--with-deep-init` selections stay scoped unless you
pass `update --with-manual`, `update --manual ...` or `update --no-manual`. Both modes migrate `git`
to `git-master`, restore displaced files when a skill or host is removed and keep personal
instructions as configured unless changed with `--instructions` or `--no-instructions`.
A conflicting unmanaged destination stops the update.

Use `update --local` for a reviewed checkout
or an earlier revision without pulling. If an installed file or link changes locally, update and
removal stop. Save your edits separately and restore the recorded version before continuing.
The manager rolls back file moves on errors. Git checkout changes are separate.

For a temporary bundle without installing anything, run `./agent-toolkit stage`. It prints the
directory containing the policy and eight everyday skills.

## Manual commands

Manual commands run only on explicit request. Use any of them directly from this checkout
in any agent by replacing the example path with the full path to its `SKILL.md`.

### Deep Init

[Deep Init](manual/deep-init/SKILL.md) creates, audits or refreshes repository guides.

```text
Use deep-init at /path/to/agent-toolkit/manual/deep-init/SKILL.md to initialize this repository.
```

Append “audit only” for a read-only assessment or “refresh the database guides” for a focused update.

### Garden Codebase

[Garden Codebase](manual/garden-codebase/SKILL.md) audits repository health and cleanliness,
revamps messy layout or architecture in verified waves, strengthens automated checks, tidies dead
weight and tracked clutter or turns a recurring bug into a structural guardrail. When you
explicitly ask it to include past threads, it tracks analyzed sessions incrementally in a
gitignored `.local/garden-codebase/` ledger.

```text
Use garden-codebase at /path/to/agent-toolkit/manual/garden-codebase/SKILL.md to audit this repository.
```

Use “audit this repo”, “audit this repo and check past threads”, “harden and tidy this repo”,
“revamp this codebase” or “encode that mistake into the repo”.

### Polish Loop

[Polish Loop](manual/polish-loop/SKILL.md) helps you refine a product, feature or deliverable by
using it first, making focused improvements and replaying the real task without losing what
already works.

```text
Use polish-loop at /path/to/agent-toolkit/manual/polish-loop/SKILL.md to polish the mobile draft flow.
```

Say “a quick pass” for a narrow fix, “to the max” for a deeper polish pass, or “review only” to keep
the project unchanged.

### Installing native manual commands

Add `--with-manual` to preview and install all manual commands (or run `./agent-toolkit update --with-manual`
on an existing install), or select a specific one with `--manual deep-init`, `--manual garden-codebase`
or `--manual polish-loop`. Use `$deep-init`, `$garden-codebase` or `$polish-loop` in Codex, and the
same names with a `/` prefix in Claude Code, Antigravity (including T3 Code) and Cursor.

The eight everyday skills keep their normal locations. Manual commands use each selected client’s
own skills directory under `$CODEX_HOME` (default `~/.codex`), `~/.claude`, `~/.gemini/config` and
`~/.cursor`. This keeps them out of `~/.agents/skills/` shared discovery while staging
`disable-model-invocation: true` (and Codex's `allow_implicit_invocation: false`) so they only run
when explicitly invoked. Existing installations can also use the file paths above without
reinstalling.
