# Explain Clearly

An agent skill for explaining code, concepts, and ideas in plain language while preserving the details that matter. It guides an assistant to answer the question first, define unfamiliar terms where they appear, and choose a format that shows how the parts fit together: a short example, a comparison, a trace, or a diagram.

The skill's name is **`explain-clearly`**. [`SKILL.md`](SKILL.md) is the entry point, with three optional Markdown guides for difficult questions. The runtime bundle has no code dependencies and can be inspected before installation.

## Install

Use the [toolkit staging instructions](../../INSTALL.md). The [standalone installation records](docs/installation.md) describe earlier releases.

## Example: one object or two?

Why does `b[0].append(2)` affect `a` after `b = a[:]`, but `b[1] = [9]` does not?

![After append, a[0] and b[0] both point to the same [0, 2] list. After assignment, a[1] still points to [1] while b[1] points to the new [9] list.](docs/images/shared-list.svg)

Both first slots point to one inner list, so editing that list is visible through either slot. Assigning to the second slot changes only where `b` points.

## When to use it

Use it for explanations, code walkthroughs, comparisons, or a second attempt at something that did not make sense. Once your agent has loaded the skill, try:

- “I know basic Java but not Spring. What does dependency injection actually mean?”
- “Why does changing one row change all three rows in this Python list?”
- “I am lost. Explain that again with a smaller example.”

The skill is scoped to explanation requests. Implementation-only tasks and ordinary copyediting are outside its intended scope.

## How it guides the answer

- **Start with the answer.** Establish the central idea before adding background.
- **Ground the explanation.** Inspect supplied material and separate supported behavior from inference or execution evidence.
- **Connect the steps.** Explain what changes and why the next step follows.
- **Define terms in context.** Preserve useful technical vocabulary and explain unfamiliar terms when they first appear.
- **Show the relationship.** When prose hides a branch, shared object, or moving value, show it in a compact trace or diagram. Keep the main takeaway readable when graphics are unavailable.

Explicit requests for length, language, format, and depth take precedence over the skill's defaults. Its final check asks the agent to verify examples and remove repetition while preserving conditions and uncertainty.

### Optional reference guides

| Guide | What it adds |
| --- | --- |
| [Evidence and sources](references/evidence-and-sources.md) | Match claims to applicable evidence, resolve version or scope conflicts, distinguish inference from observation, and cite the support actually available. |
| [Explanation patterns](references/explanation-patterns.md) | Handle long requests, code state changes, quantitative reasoning, mechanisms, interpretations, and decisions without losing essential connections. |
| [Worked examples](references/worked-examples.md) | Six original examples showing useful code traces, numerical comparisons, source reconciliation, uncertainty, interpretation, and a one-sentence answer. |

The core tells the agent when each guide is useful. Simple questions can use the core alone. Writing references support the skill's design; facts in an explanation still need evidence appropriate to the user's question.

## Contributing and support

Maintained by [jamestesting0](https://github.com/jamestesting0). Open an [issue](https://github.com/jamestesting0/agent-toolkit/issues) with a minimal, non-sensitive example and the agent or model when an explanation fails or installation is unclear.

Clearer examples and documentation are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) for the contribution workflow and checks.

## Sources and license

Explain Clearly is an original synthesis informed by other explanation skills and documentation guidance. [Sources and attribution](docs/sources.md) records those influences and the ideas they contributed.

Released under the [MIT License](LICENSE).
