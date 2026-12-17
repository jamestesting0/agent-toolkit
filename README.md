# Agent Toolkit

Personal instructions and portable skills for engineering, research and technical communication.
The personal policy lives in [instructions/AGENTS.md](instructions/AGENTS.md). You can also use each skill independently.

| Skill | Try asking |
| --- | --- |
| [Deep Init](skills/deep-init/SKILL.md) | “Prepare this repo for the next maintainer. Where do I add a feature, and which local rules and checks matter?” |
| [Research](skills/research/SKILL.md) | “Study how established projects handle this before we pick an architecture. Which assumptions transfer?” |
| [Karpathy Guidelines](skills/karpathy-guidelines/SKILL.md) | “Should the scheduled job share the interactive handler? Choose the cleanest boundary.” |
| [Optimize](skills/optimize/SKILL.md) | “Where are we losing time in CI?” or “Make this command faster without returning stale data.” |
| [Review Work](skills/review-work/SKILL.md) | “Gate review this change. Try to disprove each finding.” |
| [UI Clarity](skills/ui-clarity/SKILL.md) | “Show me a quieter layout that keeps the map and filters.” |
| [Visual Review](skills/visual-review/SKILL.md) | “Compare both versions at phone width. Can I still edit and get back?” |
| [Explain Clearly](skills/explain-clearly/SKILL.md) | “Walk me through one request and show where the state changes.” |

## Try a local copy

From the checkout run `./scripts/stage.sh`. It prints a fresh temporary directory containing
`AGENTS.md` and one folder per skill under `skills/`. It leaves active settings alone. Inspect the output before using it. The Markdown skills need no plugin or running service.

1. Start with an empty test project outside this checkout. Copy the desired staged skill folders
   into the agent's project skills directory. Keep each folder name and its contents together.
2. Review the staged personal policy before adopting it. It reflects James's preferences. Use a
   disposable profile or merge the relevant parts into existing instructions. Preserve local rules.
3. Open a fresh session and check discovery, activation and the ability to read references.
   Try “Explain how retry works” and “Implement retry” to check that the agent distinguishes intent.
4. For updates compare against the previous staged files and preserve local edits. Remove only
   copies you installed and restore saved settings to roll back. Avoid duplicate user and project copies.

See the [host notes](docs/hosts.md) for setup and [source history](docs/sources.md) for attribution.
