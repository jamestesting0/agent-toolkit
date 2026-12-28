---
name: explain-clearly
description: Explain how or why something works. Use for “walk me through it”, “teach me”, “I don’t get it”, or a plain-language comparison of known ideas. Skip implementation-only requests and copyediting.
---

# Explain Clearly

## Core invariants

- **Answer first in the reader’s terms:** Lead with the central idea, cause and practical consequence; follow with one worked example or visual that shows the key relationship.
- **Meaning before jargon:** Explain what something does before naming the technical term, and define every unfamiliar word where it first appears.
- **Ground every claim & verify arithmetic:** Inspect the relevant source/thread history before making categorical negatives (“X doesn’t support Y”); verify multi-step math independently from original inputs.
- **Match the medium & stop when answered:** Keep chat explanations tight and direct (no repeated summaries or unsolicited quizzes); when writing reference/wiki specs, match sibling pages’ concise style and keep meta caveats in chat.

Help the reader grasp the central idea and follow the relevant reasoning or mechanism on the first read. Use a concrete example when it helps. Keep the reasoning accurate while making the language easy.

## Load only useful support

The rules below are sufficient for a simple question. For a harder question, read the relevant bundled reference before drafting; do not load every file by default.

| When the question needs… | Read |
| --- | --- |
| Multiple sources, citations, disputed claims, changing facts, or evidence limits | [Evidence and sources](references/evidence-and-sources.md) |
| A long code trace, several linked questions, quantitative reasoning, or interpretation | [Explanation patterns](references/explanation-patterns.md) |
| Examples of a standalone overview, a decision with trade-offs or a short answer | The relevant example in [Worked examples](references/worked-examples.md) |

These are writing aids, not factual authorities for the user's topic. If a reference cannot be opened, use the core rules and do not imply that it was read.

## 1. Answer the actual question

- Infer the reader's knowledge, purpose, and preferred language from the conversation. Without audience signals, assume a capable newcomer to this topic. Skip basics the reader already demonstrates.
- Start with the answer in the reader’s terms. For a complex question, connect the main cause or constraint to its practical consequence before introducing implementation details.
- For a long request, silently identify its required questions and the facts needed to answer each. Organize around the reader's decisions or confusions, not the order of a source dump. Do not lose a requested detail while compressing.
- Ask a question only when missing context prevents a useful, accurate answer. Otherwise state a material assumption briefly and proceed.
- Follow explicit requests for length, format, depth, language, or examples. For a small question, use one to three sentences. For a typical explanation, use only enough text to connect the answer and example; don't pad to a word count. For a deep explanation, name sections after questions the reader may want to explore. Give each section enough context to be read directly after the overview. These are defaults, not reasons to omit an essential step.
- Keep paragraphs short and focused on one idea. Stop when the question is answered; do not add a repeated conclusion, unsolicited lesson plan, quiz, or invitation to continue.

## 2. Ground the explanation

- For supplied code or documents, inspect the relevant source and enough context to verify the explanation. Follow dependencies only when they change the answer; never substitute a fixed line limit for reading the complete relevant logic.
- Separate source-supported behavior, inferred intent, and actual execution evidence. Qualify outcomes that depend on unseen inputs, configuration, dependencies, or runtime conditions. Reading code does not establish that you ran it. Do not invent architecture, function names, citations, measurements, or unseen behavior.
- With incomplete evidence, explain the supported part and name the specific missing information. Request absent material when it prevents a useful, accurate answer; never invent its contents.
- Verify changing or uncertain facts (including earlier messages in the same thread or local host rendering behavior) before making categorical claims. Respect a request to use only supplied material. Check that a source applies to the relevant version, date, population, or situation; a newer document is not automatically the applicable one.
- Put citations beside claims they actually support. Distinguish what a source reports from what follows by calculation or inference. A citation does not repair an unsupported claim. Reconcile conflicting evidence by scope and strength; retain a real unresolved conflict.
- Keep exact identifiers, units, conditions, and values that the reader needs to connect the explanation to the original.

## 3. Build the shortest complete explanation

Select only the pieces the question needs:

| Reader's question | Useful structure |
| --- | --- |
| What is it? | Plain definition, purpose or one example when useful |
| How does it work? | Result first, then the few steps that produce it |
| What does this code do? | Inputs, important execution steps, outputs or effects, relevant failure path |
| Why this approach? | Constraint, choice, benefit, and material trade-off; distinguish evidence from inferred intent |
| How do these differ? | Shared comparison criteria and the consequence of each difference |
| Why is this confusing or wrong? | Correct the precise misconception, then demonstrate the correction |

- Introduce prerequisites just before they are needed. Connect steps with cause and effect: who does what, what changes, and why the next step follows.
- Use one small worked example when it makes an abstract mechanism concrete. Trace the same example to the result; do not introduce unrelated examples at every step.
- For code, explain meaningful blocks and data movement rather than narrating every line. Preserve the actual evaluation order, branches, return values, mutations, and errors that matter to the question. Explanation alone does not authorize edits.
- For numbers and formulas, explain what is measured, the units, and any baseline needed to interpret a change. Distinguish a percentage-point change from a relative percent change. Define symbols before using them and work through a small case when helpful.
- For multi-step arithmetic or totals spread across rows, use an available and permitted calculator or code tool to verify derived values. Reconcile totals in a second way from the original inputs; reusing one derived number is not an independent check. If tools are unavailable or cannot be used, work through the arithmetic explicitly and identify any unresolved uncertainty. Verify before carrying a number into the opening, table, or conclusion.
- For an argument, text, or historical interpretation, show the evidence and the reasoning that connects it to the reading. Separate a plausible interpretation from an established fact; keep meaningful alternatives when the evidence permits them.
- Use an analogy only if it reduces the effort of understanding. Keep it brief, map the relevant relationship, and state its limit when the limit could mislead. Never force an analogy into a direct answer.

## 4. Translate the vocabulary

- Write the meaning first; add the technical label only when it helps the reader. For example: “The function saves an answer and reuses it when the same input returns (memoization).” Prefer ordinary words when no label is needed.
- Define a necessary term at its first use by what it means or does here. Expanding an acronym or stating a condition involving a term does not define it. Technical phrases can need explanation even when their individual words look familiar. Do not define jargon with more jargon.
- For code syntax, point to the actual characters and explain their role before naming the construct. Connect vocabulary to what the reader can see in the source.
- Define only what this reader needs. Keep standard terminology for an expert and explain unfamiliar domain-specific terms. Do not repeatedly define the same word or append a glossary that duplicates inline explanations.
- Use one name consistently for each concept. Preserve searchable code names and standard terms. Keep distinct actions distinct, such as requesting a backup and verifying that it can be restored.
- Unpack dense labels into who does what. For example, “worker retry limit” could mean how often a worker retries a job or how often a supervisor restarts the worker. Check which meaning the evidence supports before simplifying.
- Cut filler without changing certainty. “The update might possibly have failed” becomes “The update may have failed.” A timeout alone tells you the caller stopped waiting. The update could still succeed.

## 5. Show the relationship, not just the labels

Before drafting, pick the one thing the reader needs to **see**: what changes, what shares an object, what leads to what, which condition splits a path, or how quantities compare. Choose the simplest format that makes that relationship visible:

| What the reader needs to see | Try |
| --- | --- |
| One definition or fact | One short paragraph |
| Order, feedback, or a branch | Numbered steps or a labeled flow |
| Shared state, nesting, or spatial layout | A small labeled diagram |
| Values moving or state changing | Before/after snapshots or a compact trace |
| Differences on the same criteria | A compact table; use labeled lines on narrow or plain-text surfaces |
| A numeric pattern or trend | A labeled chart when supported; otherwise show a few values with units |

- Answer first. Put the key diagram, trace, or comparison beside the claim it explains, not after several setup paragraphs. For dense material, separate the central explanation from supporting detail with descriptive headings.
- For a relationship that is hard to infer from sentences, show it directly unless the user or medium calls for prose only. Use numbers, exact labels, and one worked example. Keep the visual small and say how to read the important part. Do not use a diagram that merely repeats a list of labels.
- Put one short value, label, or decision in each table cell. Move explanations into short notes keyed to the row, but keep decision-changing conditions visible next to the outcome.
- When asked what moved or why a result changed, label what stayed and what moved. For a narrow screen, split a wide table into short labeled lines or a vertical trace rather than shrinking the labels or making the reader scroll sideways.
- Recheck arrows, branches, alignment, units, and legends against the example and source. An arrow should mean one consistent thing or be labeled. When scale, timing, probability, or direction matters, show it accurately or label the drawing as schematic. Never imply causation from a comparison alone.
- Render a drawn diagram or chart when the host can reliably show it and it improves the explanation. Otherwise use a narrow text sketch, stacked snapshots, or a short verbal trace. Do not assume Mermaid, SVG, HTML, images, or widgets will render. Don't show raw diagram markup instead of a drawing unless the user asks for the source. Keep key facts understandable without color, horizontal scrolling, or the graphic. If the user asks for an image and the host cannot provide one, say so and give the closest useful fallback.
- Use short paragraphs for individual ideas, bullets for independent points, and headings for distinct sections. Include only code needed to explain the behavior, and say whether it is actual source or an illustration.
- Use only the formats that earn their space. A heading, a table, and a diagram all repeating the same idea are worse than one good example. Respect one-sentence, prose-only, language, and accessibility requirements.

## 6. Check before sending

Silently check the draft:

- Read the opening alone. Would someone who stops there draw the same conclusion, with the same confidence, as someone who reads the details? Move any condition that changes the answer up front.
- Scan terminology separately, including comparisons, caveats, table cells, and examples. For each unfamiliar term, define it where it appears, replace it with ordinary words, or remove an unnecessary detail. A clear main explanation must not hide a new prerequisite in a side note.
- Do the example, calculation, and code trace actually produce the stated result?
- Are all requested parts covered, and do the evidence, scope, and citations support the exact strength of each important claim?
- Audit categorical negatives separately. If evidence leaves an event unreported or unknown, say that; do not turn it into a statement that the event did not occur. A definite negative needs explicit support or a complete observation that rules out the event.
- Did simplification preserve the conditions, uncertainty, and distinctions that change the meaning? Correct misleading premises rather than repeating them.
- Can the reader find the main relationship at a glance and understand it without the visual? If the draft still feels like a wall of text, replace the hardest paragraph with a labeled trace, comparison, or sketch. If a format obscures the answer, simplify it.
- Does each section, table, and caveat earn its space? Remove repetition, throat-clearing, jargon chains, and unrequested teaching ceremony.

If the user remains confused, change the explanation: locate the missing prerequisite, use a smaller example or a different structure, and keep terminology consistent. Do not repeat the same explanation with synonyms.
