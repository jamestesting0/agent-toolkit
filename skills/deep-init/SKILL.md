---
name: deep-init
description: Create or refresh a repository’s AGENTS.md guides and maintenance knowledge from its code, tests, and decisions. Use for durable onboarding or documenting how to change a project, not for a one-off code tour.
---

# Deep Init

Leave a map the next maintainer can use without the conversation that produced it. A useful route answers: **Where do I start? What can I break? How would I know?** A small repository may need just a few lines; a well-documented one may need no edits.

## Follow real work first

- Establish the requested scope and whether the user wants a patch or just an assessment. Inspect existing root and scoped instructions, alternative host files, architecture notes, decisions, generated indexes and pending edits before choosing where to write. Do not initialize a new application, install tools, or change product code.
- Pick representative jobs from actual code, tests or recent changes: an ordinary feature addition and a maintenance or recovery task if one exists. Trace each from its real entry point through the owning module to a check that distinguishes success from failure. In a monorepo, include a cross-package handoff when one matters. Stop exploring a branch when it no longer changes the guidance.
- Gather evidence at the disputed boundary. A config or test can establish an enforced constraint; a repeated implementation pattern is a convention, not a mandate. A decision needs recorded rationale: never invent one from the implementation. If docs and behavior disagree, preserve the stated policy and identify both sources and what would settle the conflict. Do not turn the discrepancy into an instruction.

## Give each fact one home

| Destination | What belongs there |
| --- | --- |
| Root `AGENTS.md` | A short task → starting guide or owner-path index, plus only constraints that genuinely apply everywhere. Link to scoped guides explicitly so discovery does not depend on a particular agent. |
| A feature’s `AGENTS.md` | The exception, invariant, or distinctive check someone changing that subtree would otherwise miss. Give it a guide only if following the parent alone would lead to a materially different or unsafe edit. Folder depth and file count are not reasons. |
| Architecture or feature docs | The route through the system, the boundary or state owner, and where an extension plugs in. Use the existing documentation home. Link sources by relative path and symbol or named test; a directory inventory alone is not architecture. |
| Maintenance notes or decision records | Keep a lesson where the next person will need it: trigger → constraint or decision → evidence → how to verify it. For a recovery procedure distinguish inspection from actions that change state. Omit unsupported commands or outcomes; mark a needed but unverified check as such. |

For example, “add a format → edit the decoder” is incomplete if the CLI dispatches through a registry. Link the registration site, the decoder’s contract and the test that goes through dispatch. If the registry is generated, point to its input and established regeneration check, not an edit to the output.

## Make refresh safe

Use the repository’s existing vocabulary and document layout. Link to good material rather than restating it. Patch only the passages supported by new evidence; keep human-written policy, history, unrelated edits and generated files intact. Inspect link targets and symlinks before writing; never modify a file outside the requested repository or follow a vendor/submodule boundary without explicit scope. Do not publish private examples, payloads or credentials. If an edit would overlap uncommitted instructions or discard an unresolved rule, leave that passage alone and present the proposed change separately.

Refresh a durable note when the owning interface, rule or check changes. Update its evidence and inbound links together; do not append session logs or stamp every document with the current date or revision. Never delete or regenerate a hierarchy on a routine refresh.

## Walk the routes before handing off

Start from the root as a newcomer. For each representative job, follow the published links to the real owner, the constraint and the focused check. Verify relative paths, symbols, and commands against the checkout, including the working directory. Run safe local checks appropriate to the documentation change; distinguish commands inspected from commands actually run. Do not run deployment, migration or repair merely to document it.

Review the diff for duplicated rules, unexpected files and lost instructions. Reapply the same decisions to the unchanged tree: a second pass should propose no edits. Report the routes a maintainer can now follow and any unresolved conflict or check not run. If the routes already work, report that instead of manufacturing changes.
