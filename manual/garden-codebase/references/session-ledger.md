# Incremental Session Ledger (`.local/garden-codebase/`)

Use this guide **only when the user explicitly asks** to inspect or learn from past agent threads
or sessions. Never discover, list or read past sessions during ordinary `garden-codebase` runs.

## Local storage and git safety

Keep all state inside `<repo-root>/.local/garden-codebase/`:

- `sources.json` — index of analyzed and skipped sessions with watermarks so unchanged threads are
  never re-read.
- `patterns.md` — compact, in-place ledger linking recurring patterns, affected paths, source
  thread IDs, standing user decisions and resolved guardrails.

Before writing in a git repository, check `git check-ignore -q .local/garden-codebase`. If it is
not ignored, append `.local/garden-codebase/` to the path returned by
`git rev-parse --git-path info/exclude` (works in worktrees without dirtying tracked `.gitignore`).
If the user asked for zero disk writes, skip writing the ledger and report findings in chat only.

Never write credentials, API keys, private payloads or raw transcripts into `.local/garden-codebase/`.

## Workspace-scoped discovery

1. **Prefer the host's native thread tools** when available, scoped to the current project and
   excluding subagent child threads whose outcomes already appear in the parent thread.
2. **Otherwise check local session logs** only when they unambiguously match the exact current
   repository path. Never scan unrelated workspaces or private chats from other projects.
3. **Skip the current session's in-progress turn.** If no session history is accessible, note that
   briefly and continue with code and git evidence.

## Incremental watermarking (`sources.json`)

Store `{ "version": 1, "last_run_at": "<iso>", "sources": { "<kind>:<id>": { ... } } }` where each
entry records `kind`, `title`, `updated_at`, `cursor` (last position or byte offset read), `status`
(`analyzed` | `skipped` | `partial`), `analyzed_at` and a one-line `summary`.

- **Unchanged watermark (`updated_at` and `cursor` match):** skip without reading.
- **Grown thread (watermark advanced):** read only messages after the saved `cursor`.
- **Trivial or off-topic thread:** mark `"status": "skipped"` with its watermark so future runs
  skip it immediately.
- **Long threads and bounded batches:** read user messages and final outcomes first (never raw tool
  logs unless tracing a specific defect). For a very long thread, read the opening request and
  newest turns first to capture the goal, corrections and outcome; save the highest position read
  as `cursor` and mark `"status": "partial"` if unread middle history still matters. On a large
  backlog, process roughly 10-15 recent non-trivial threads per run, save watermarks and report how
  many older threads remain.
- **Recovery:** if `sources.json` is missing or unreadable, rebuild it from scratch without
  touching `patterns.md`.

## Maintaining `patterns.md`

Update `patterns.md` **in place** — merge new evidence into existing entries rather than appending a
chronological diary, and preserve any manual edits the user made. Keep three short sections:

- **Active patterns:** recurring mistakes, fragile areas or verification gaps (`id`, `status: open`,
  affected paths, concise evidence, source IDs, proposed lever).
- **Standing decisions (do not re-propose):** approaches, tools or refactors the user explicitly
  rejected, reverted or ruled out (reason and source ID).
- **Resolved / encoded:** patterns fixed or guarded (guardrail or commit and source IDs).

Prune stale or duplicate entries as patterns resolve so the ledger stays small and high-signal.
