# Codex and Claude collaboration protocol

## Purpose

Codex, Claude Code, and Claude Design may all contribute to this repository. The objective is to combine their strengths without creating competing sources of truth, overwriting work, or turning generated artifacts into unreviewed product decisions.

## Source-of-truth order

For the Pimpim website, use this order when evidence conflicts:

1. The current task and explicit user instructions.
2. Current local code and Git state.
3. Approved repository documentation under `docs/` and `PRODUCT.md`.
4. Real business material identified by `AGENTS.md`.
5. Visual probes, plans, handoffs, and agent conversations.
6. Agent auto-memory and inference.

An item from a lower tier never silently replaces an approved item from a higher tier. Raise the conflict to the user or mark the proposal as pending.

## Ownership

- One writer owns a task and its files at a time.
- If Codex and Claude work simultaneously, use separate branches or worktrees. Do not use the same dirty working tree for parallel writes.
- The user decides task ownership and when work is handed from one model to another.
- A visual exploration is not authorization to alter the production implementation.
- Before editing, inspect the current branch and `git status --short`. Treat unknown changes as user-owned.
- Never discard, reset, reformat, or replace unrelated changes to obtain a clean tree.

## Task start

Before a material change, record or communicate:

1. Intended outcome.
2. Active owner.
3. Files expected to change.
4. Source documents that apply.
5. Verification appropriate to the risk.

For design work, read `docs/brand/BRANDBOOK.md`. For business facts, read `PRODUCT.md` and the source dossier named in `AGENTS.md`.

## Design decision flow

1. Gather content, constraints, and real media.
2. Produce clearly differentiated visual probes.
3. Ask the user to select, combine, or reject directions.
4. Record the approved decision in the brandbook or a future design-system document.
5. Prototype the highest-risk interaction in isolation.
6. Implement incrementally and verify visually on desktop and mobile.

Claude Design is best used for visual exploration and annotated alternatives. Claude Code and Codex may implement or review an approved direction. The repository documentation is the bridge between them.

## Handoff format

A handoff should state:

- Outcome achieved.
- Files changed.
- Decisions made and their approval status.
- Commands and visual checks completed.
- Known limitations or unresolved questions.
- Current branch and Git status.
- Exact next recommended action.

Do not create a handoff merely to narrate routine work. Use it when ownership changes or unfinished work must continue in another tool.

## Git and external actions

- Do not commit or push unless the user asks.
- Do not deploy, submit forms, change analytics, or alter third-party services without explicit scope.
- Preserve Cloudflare Pages compatibility during the public-site phase unless an approved architecture decision says otherwise.
- Run the existing validators before declaring a public-page change complete. Add new checks only when they protect a real requirement.

## Documentation maintenance

- Keep `AGENTS.md` and `CLAUDE.md` concise and operational.
- Put brand and design decisions in the brandbook, not in agent-specific files.
- Put volatile task status in the task conversation or an explicit handoff, not in the brandbook.
- Add an architecture decision record only for a consequential choice with meaningful alternatives.
