# Agent Toolkit

Personal instructions and portable skills for engineering, research and technical communication.
The personal policy lives in [instructions/AGENTS.md](instructions/AGENTS.md). You can also use each skill independently.

| Skill | Try asking |
| --- | --- |
| [Research](skills/research/SKILL.md) | “Study how established projects handle this before we pick an architecture. Which assumptions transfer?” |
| [Karpathy Guidelines](skills/karpathy-guidelines/SKILL.md) | “Should the scheduled job share the interactive handler? Choose the cleanest boundary.” |
| [Optimize](skills/optimize/SKILL.md) | “Where are we losing time in CI?” or “Make this command faster without returning stale data.” |
| [Review Work](skills/review-work/SKILL.md) | “Gate review this change. Try to disprove each finding.” |
| [UI Clarity](skills/ui-clarity/SKILL.md) | “Show me a quieter layout that keeps the map and filters.” |
| [Visual Review](skills/visual-review/SKILL.md) | “Compare both versions at phone width. Can I still edit and get back?” |
| [Explain Clearly](skills/explain-clearly/SKILL.md) | “Walk me through one request and show where the state changes.” |

## Install

Use Python 3.10+ and Git on Windows, macOS or Linux. From the repository checkout, preview
the destinations before installing. On Windows, use PowerShell or Command Prompt.

```powershell
py -3 agent-toolkit install --dry-run
py -3 agent-toolkit install
py -3 agent-toolkit status
```

If Python is on your PATH, `python agent-toolkit` works too. For any command below, replace
`./agent-toolkit` with `py -3 agent-toolkit` on Windows.

On macOS and Linux, run

```sh
./agent-toolkit install --dry-run
./agent-toolkit install
./agent-toolkit status
```

Installation defaults to all seven skills, with personal instructions left alone. To select a
subset, use e.g. `./agent-toolkit install --agents codex claude --skills research optimize`.
Choose your options on the first install. Uninstall and reinstall to change the selection.

| Harness | Global skills | Optional personal policy |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `~/.agents/skills/` | `$CODEX_HOME/AGENTS.md`, defaulting to `~/.codex/AGENTS.md` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | `~/.claude/CLAUDE.md` |
| [Antigravity](https://antigravity.google/docs/skills/) | `~/.agents/skills/` | `~/.gemini/config/AGENTS.md` |
| [Cursor](https://cursor.com/docs/skills) | `~/.agents/skills/` | Manually merge preferences in [User Rules](https://cursor.com/docs/rules) |

Windows installs managed copies without administrator rights, Developer Mode or a Unix shell.
On macOS and Linux the manager links to one shared copy by default. Use `install --copy` to
choose copies instead. Updates preserve this choice and refresh all managed destinations.

Here `~` means your user profile, typically `%USERPROFILE%` on Windows. Compatible agents can
discover the shared directory even if you select just Codex. Claude gets its own directory. Check for
same-name overrides in host-specific folders. In T3 Code, install on the machine running the
provider. Start a fresh session to verify discovery.

### Personal instructions and existing files

Review [James's preferences](instructions/AGENTS.md) before adding `--instructions` to install.
For a customized policy, merge the desired sections manually instead. Cursor User Rules are
always manual.

If any destination is occupied, installation stops before changing your files. Preview the
same options with `--dry-run`. Only use `--replace` if you want **all listed conflicts** moved
aside and replaced. Existing settings at those paths will be inactive until restored. Backups
and installation state live under `~/.local/share/agent-toolkit/`.

## Update or remove

```sh
./agent-toolkit update       # fast-forward a clean main from origin and refresh selected skills
./agent-toolkit status       # check installed files and links against the installation record
./agent-toolkit uninstall    # remove managed links and restore backed-up paths
```

Updates are explicit and keep the original selection. Use `update --local` for a reviewed checkout
or an earlier revision without pulling. If an installed file or link changes locally, update and
removal stop. Save your edits separately and restore the recorded version before continuing.
The manager rolls back file moves on errors. Git checkout changes are separate.

For a temporary bundle without installing anything, run `./agent-toolkit stage`. It prints the
directory containing the policy and all runtime skills.

## Sources

The first public commit combined work from the three revisions below. Each link points to
the original repository, where you can follow its earlier history.

- [Global instructions](https://github.com/jamestesting0/codex-instructions/tree/52be68bef7aac1e1a352f7a6a948072bc373b834) → instructions
- [Extended Karpathy Guidelines](https://github.com/jamestesting0/extended-karpathy-guidelines/tree/0a75c2d959d007f06ba05e704c275583dec4cb2f) → skills/karpathy-guidelines
- [Explain Clearly](https://github.com/jamestesting0/explain-clearly/tree/7eecec34c6e9f049b4b7fcbefa47ebb51c276fe0) → skills/explain-clearly, including its license

The design also draws on [LAE clarity requirements](https://github.com/jamestesting0/like-an-engineer/blob/1273cce9a3ca33871b6f07df6c97408f5370202c/docs/UI-CLARITY-REQUIREMENTS.md),
[LAE study](https://github.com/jamestesting0/like-an-engineer/tree/1273cce9a3ca33871b6f07df6c97408f5370202c/src/lae/skills/lae-study),
OmO 5.1.46's review and visual QA workflows, and the [Agent Skills evaluation guide](https://agentskills.io/skill-creation/evaluating-skills).

The [ASD-STE100 skill](https://github.com/danyuchn/asd-ste100-skill/blob/3ff5599c02129656008d3775dbbb53dba60873f8/SKILL.md)
informed the guidance on naming who acts and preserving uncertainty when simplifying technical language.

### Performance guidance

- [GitLab pipeline efficiency](https://docs.gitlab.com/ci/pipelines/pipeline_efficiency/) informs the distinction between earlier failures and a shorter critical path.
- [Bazel build performance](https://bazel.build/advanced/performance/build-performance-breakdown) separates incremental and clean workloads.
- [Brendan Gregg’s performance methodology](https://www.brendangregg.com/methodology.html) covers workload characterization, resource limits and time spent waiting.
- [PyTorch benchmarking](https://docs.pytorch.org/docs/stable/benchmark_utils.html) describes warm-up, asynchronous work and repeated measurements.
