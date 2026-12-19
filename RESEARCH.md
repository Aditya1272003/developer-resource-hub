# Research Notes — Ecosystem and Demand

> Pilot research, 19 December 2026. Structure lessons only; no content copied from any project below.

## What successful repositories teach us

| Project | Structure lesson for this hub | Link |
|---|---|---|
| freeCodeCamp | Content as structured Markdown in a curriculum tree; small challenges, projects, certifications; contributor tooling and tests around content | [freeCodeCamp](https://github.com/freeCodeCamp/freeCodeCamp) |
| Awesome Lists | Curation, not collection: strict scope, one-line objective descriptions, contribution rules, linting, table of contents | [Awesome list example](https://github.com/sindresorhus/awesome/pull/3640) |
| Developer Roadmap | One Markdown file per topic node; role-based and skill-based paths; visual navigation on top of plain files | [developer-roadmap](https://github.com/nilbuild/developer-roadmap) |
| Build Your Own X | Learn by rebuilding; categories by thing built; language-tagged entries; link rot is the main risk | [build-your-own-x](https://github.com/codecrafters-io/build-your-own-x) |
| Public APIs | Tables with decision metadata (auth, HTTPS, CORS) beat bare link lists; index first | [public-apis](https://github.com/public-apis/public-APIs) |
| System Design Primer | Start-here index, trade-offs in every topic, study guide by time available, flashcards for retention | [system-design-primer](https://github.com/donnemartin/system-design-primer) |
| MDN Web Docs | Official reference quality bar: examples plus compatibility notes, beginner learning paths beside reference | [mdn/content](https://github.com/mdn/content/) |

## Demand rationale for pilot industries

- **Technology / APIs:** every other industry section depends on web and API basics; highest reuse.
- **AI / RAG:** fastest-growing builder demand; RAG is the most common first production AI pattern because it uses private data without training a model. See [LangChain RAG docs](https://docs.langchain.com/oss/python/deepagents/rag).
- **Fintech calculators:** EMI, SIP and tax tools are searched daily in India and are testable, reusable code — ideal pilot proof.
- **Education / gamification + IELTS:** matches the maintainer's own products and audience; official IELTS owners' materials are the quality benchmark.
- **Business templates:** founders and shop owners need SWOT, plans and dashboards more than theory; templates are reusable assets.
- **Automation / n8n:** workflow automation connects every industry; n8n is self-hostable, which suits small teams. Docs source: [n8n-docs](https://github.com/n8n-io/n8n-docs).

## Rules taken from research

1. Curate, do not dump. Every entry must earn its place.
2. Metadata tables (difficulty, time, prerequisites, auth, licence) help decisions.
3. One topic = one file, predictable path, template-enforced.
4. Code must run and be tested, or it is labelled untested.
5. Link checking is automated; link rot killed more lists than bad writing.
6. Beginner path first, depth second. Simple presentation, powerful organisation.
