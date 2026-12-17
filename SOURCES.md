# Sources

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

### Optimization and workflow guidance

- [GitLab pipeline efficiency](https://docs.gitlab.com/ci/pipelines/pipeline_efficiency/) informs the distinction between earlier failures and a shorter critical path.
- [Bazel build performance](https://bazel.build/advanced/performance/build-performance-breakdown) separates incremental and clean workloads.
- [Brendan Gregg’s performance methodology](https://www.brendangregg.com/methodology.html) covers workload characterization, resource limits and time spent waiting.
- [PyTorch benchmarking](https://docs.pytorch.org/docs/stable/benchmark_utils.html) describes warm-up, asynchronous work and repeated measurements.
- Eliyahu Goldratt’s *Theory of Constraints*, John Seddon’s *Failure Demand*, Donald Reinertsen’s *The Principles of Product Development Flow* and Anthropic’s [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) inform rethinking approaches before tuning steps, eliminating rework, shrinking batch size and separating deterministic tooling from judgment.

## Repository onboarding

[Oh My OpenAgent’s Deep Init](https://github.com/code-yeongyu/oh-my-openagent/blob/ae6ec0e670844ec748be34be2addf14ee02e1c87/packages/shared-skills/skills/init-deep/SKILL.md) illustrates hierarchical guidance.
[Elo Bot’s task index](https://github.com/jamestesting0/elo-bot/blob/494d4795737e137075bf1d5a8858dcee83990d30/AGENTS.md) illustrates the split between root instructions, scoped rules and guides.

## Git workflows

- Oh My OpenAgent’s [Git](https://github.com/code-yeongyu/oh-my-openagent/blob/ae6ec0e670844ec748be34be2addf14ee02e1c87/packages/shared-skills/skills/git/SKILL.md) and [GitHub](https://github.com/code-yeongyu/oh-my-openagent/blob/ae6ec0e670844ec748be34be2addf14ee02e1c87/packages/shared-skills/skills/github/SKILL.md) skills informed branch verification and merge safeguards.
- [GitHub’s Git Commit](https://github.com/github/awesome-copilot/blob/66ba5f9707b703ba5e699f5361e29ec86040b580/skills/git-commit/SKILL.md) covers repository conventions and unfinished operations.
- [OpenAI’s Yeet](https://github.com/openai/skills/blob/49f948faa9258a0c61caceaf225e179651397431/skills/.curated/yeet/SKILL.md) and [gstack’s Ship](https://github.com/garrytan/gstack/blob/37b3e49dfba2c55af12d7ab7d9ad1d13a7cc022b/ship/SKILL.md) informed PR preparation and release checks.

## Codebase health and gardening

- Lauren Tan’s [pstack](https://github.com/poteto/plugins/tree/main/pstack) (*Encode Lessons in Structure*, *Boundary Discipline*, *Type System Discipline*, *Subtract Before You Add* and the refactoring playbook) informed the enforcement ladder, behavior-pinned wave revamps and structural guardrails in `manual/garden-codebase`.
- OpenAI’s [Harness engineering](https://openai.com/index/harness-engineering/) informed mechanical boundaries, self-correcting check failures and incremental drift cleanup.
- John Ousterhout’s *A Philosophy of Software Design*, Michael Feathers’s *Working Effectively with Legacy Code* and Gloaguen et al., [Evaluating AGENTS.md](https://arxiv.org/abs/2602.11988), informed deep modules over shallow wrappers, characterization pinning before revamps and keeping written guides tight.
