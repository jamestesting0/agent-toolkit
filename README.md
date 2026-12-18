<h1 align="center">Agent Toolkit</h1>

<p align="center">
  <strong>Spend less time supervising your coding agent.</strong><br>
  Eight portable skills for Codex, Claude Code, Antigravity and Cursor.
</p>

<p align="center">
  <a href="#quick-start">Quick start</a> ·
  <a href="#skills">Skills</a> ·
  <a href="INSTALL.md">Installation guide</a>
</p>

## Quick start

Paste this into your coding agent, then start a fresh session.

```text
Install the default skills from https://github.com/jamestesting0/agent-toolkit
for the agent I’m using now. Clone or reuse the repo outside my project.
Follow INSTALL.md. Preview first and ask before replacing existing files.
Keep my personal instructions intact. Verify the install and report the location.
```

## Skills

Describe the outcome in plain language. Your agent can pick the right skill for the job.

| Skill | What you can stop repeating |
| :--- | :--- |
| [**Research**](skills/research/SKILL.md) | “Study real projects. Tell me what fits ours and why.” |
| [**Karpathy Guidelines**](skills/karpathy-guidelines/SKILL.md) | “Keep it simple. Fix the cause and test the fix.” |
| [**Optimize**](skills/optimize/SKILL.md) | “Find a smarter workflow or fix the bottleneck. Prove the gain.” |
| [**UI Clarity**](skills/ui-clarity/SKILL.md) | “Make the next step obvious. Keep the controls I need.” |
| [**Visual Review**](skills/visual-review/SKILL.md) | “Check the actual screen. Can I reach every control on mobile?” |
| [**Review Work**](skills/review-work/SKILL.md) | “Try to break it. What would stop us from shipping?” |
| [**Git Master**](skills/git-master/SKILL.md) | “Leave my other edits alone. Check what’s going into the push.” |
| [**Explain Clearly**](skills/explain-clearly/SKILL.md) | “Give me the answer first. Let me choose how deep to go.” |

### Maintaining a repository?

Manual commands run **only when you ask** and stay out of automatic skill discovery.

- [**Deep Init**](INSTALL.md#deep-init) — maps where changes belong, which rules apply and how to verify them in `AGENTS.md` and project guides.
- [**Garden Codebase**](INSTALL.md#garden-codebase) — audits repository health and cleanliness, revamps messy structure in verified waves, adds mechanical checks and turns recurring bugs into guardrails.
- [**Polish Loop**](INSTALL.md#polish-loop) — improves a real user task through focused, evidence-led passes without losing what already works.

---

[Update or uninstall](INSTALL.md#update-or-remove) · [Personal instructions](instructions/AGENTS.md) · [Sources](SOURCES.md)
