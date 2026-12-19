# Contributing

Thank you for helping build a trusted resource.

## Ground rules
- Original content only. Never copy text, code or assets without a licence that allows it; credit sources.
- Curate, do not dump. Every resource must be maintained, relevant and personally recommendable.
- Simple English. Explain jargon when you must use it.
- Code must run. Include tests, or label the example untested and explain why.
- No secrets, API keys, personal data, insecure examples, fake numbers or marketing claims.
- Finance and healthcare content is educational, not personal advice or clinical software.

## Adding a topic
1. Check [TOPIC-INVENTORY.md](TOPIC-INVENTORY.md) and open an issue first for new topics.
2. Copy [templates/topic-template.md](templates/topic-template.md); complete all 15 sections.
3. Verify every external link on the day you write it; prefer official documentation.
4. Run `python3 scripts/check-links.py` and the code tests; paste results in your PR.
5. One topic per pull request. Small, reviewable, complete.

## Style
Lowercase kebab-case paths, searchable headings, tables for decision metadata, difficulty/time/prerequisites in every topic header.

## Review
Maintainers check accuracy, licensing, link health, code tests and readability. A topic merges only when all quality gates in [ARCHITECTURE.md](ARCHITECTURE.md) pass.
