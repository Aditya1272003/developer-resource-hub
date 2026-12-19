# Architecture

## Directory design
Industry folders hold topic guides. Reusable assets live separately so they can be copied without the guide: `code-snippets/`, `calculators/`, `templates/`, `starter-kits/` (Phase 2), `project-ideas/` (Phase 2). Root holds governance: README, CONTRIBUTING, CODE_OF_CONDUCT, SECURITY, SUPPORT, ROADMAP, CHANGELOG, LICENSE, RESEARCH, TOPIC-INVENTORY, ARCHITECTURE, PROGRESS.

No empty directories. A folder is created only when its first real file lands.

## Naming conventions
- Folders and files: lowercase kebab-case (`rest-apis.md`, `emi-calculator.js`).
- Topic guide: `<industry>/<area>/<topic>.md` or `<industry>/<topic>/README.md` when it has code.
- Tests sit beside code: `emi-calculator.test.js`, `test_utilities.py`.
- Content IDs in inventory order; never rename a published path without a redirect note in CHANGELOG.

## Topic template
`templates/topic-template.md` — 15 sections: introduction, purpose, real-world use, how it works, architecture, popular tools, implementation, code, best practices, common mistakes, security, performance, project ideas, learning resources, further reading. Header carries difficulty, time, prerequisites.

## Navigation
README table of contents → industry index → topic. Every topic links back to its industry and to related topics. Searchable headings, no keyword stuffing.

## Quality gates (a topic is done only when all pass)
1. Template complete, simple English, no copied content.
2. Every external link verified at writing time; automated link check in CI.
3. Code runs; tests pass locally and in CI; untested code labelled.
4. No secrets, no insecure examples, licences respected.
5. Internal links checked by `scripts/check-links.py`.

## Maintenance system
- Monthly: link check, stale-resource review, dependency check.
- Quarterly: inventory re-prioritisation from issues/discussions.
- CI on every PR: markdown lint, link check, JS/Python/SQL tests.
- Resources are never auto-replaced; a human validates relevance first.

## Milestones with measurable completion criteria
- **Pilot (this build):** 6 topics complete, all code tests green, internal link check 0 failures, foundation files present.
- **Phase 2:** 30-40 topics, 3 starter kits, learning paths for 3 roles, CI green on GitHub.
- **Phase 3:** remaining inventory, case studies, benchmarks, translations considered.
- **Public launch gate:** maintainer approval of name, visibility, licence; README claims match reality.
