@AGENTS.md

# Claude Code

- Treat the files linked from `docs/README.md` as the shared project record. Do not rely on a Claude conversation, Design artifact, plan, or auto-memory as the only source of an approved decision.
- Before brand, copy, layout, motion, or frontend work, read `docs/brand/BRANDBOOK.md` and the relevant source documents listed there.
- Before making changes that may overlap another model or person, follow `docs/ai/COLLABORATION.md` and inspect `git status --short`.
- Claude Design output is exploratory until the user approves it and the decision is recorded in the repository. Do not translate an unapproved visual probe directly into production code.
- Keep the public site static and Cloudflare Pages-compatible unless an approved architectural decision explicitly changes that constraint.
- Do not commit or push unless the user asks for it.
