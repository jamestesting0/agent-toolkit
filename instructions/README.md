# Codex Instructions

Practical instructions for coding agents to complete authorized work, verify results, and communicate clearly.

## Use

Review [AGENTS.md](AGENTS.md) and merge selected defaults at the appropriate location:

| Scope | Path |
| --- | --- |
| Global Codex defaults | `~/.codex/AGENTS.md` |
| One repository | `<repository>/AGENTS.md` |

Keep project-specific commands and conventions in repository guidance. Avoid installing duplicate copies at both levels.

## Policy

- Complete work within the agreed scope; resolve routine ambiguity with reversible assumptions.
- Add tests for concrete risks, choose the smallest reliable scope, and reuse existing checks.
- Delegate when authorized and when the benefit exceeds coordination costs.
- Preserve user changes and write self-contained final responses.

## Skills and sources

Complements [Extended Karpathy Guidelines](../skills/karpathy-guidelines/SKILL.md), which covers engineering judgment and test design. If the skill is unavailable, the agent continues under available instructions.

Informed by [OpenAI's prompting guidance](https://developers.openai.com/api/docs/guides/latest-model), [Google's testing guidance](https://abseil.io/resources/swe-book/html/ch14.html), and [Meta's test-generation research](https://discovery.ucl.ac.uk/id/eprint/10218052/1/fse25_industry_paper_arXiv.pdf). See [Codex instruction discovery](https://learn.chatgpt.com/docs/agent-configuration/agents-md) for precedence and configuration.
