# Code Snippets

Tested, reusable utilities.

- `javascript/utilities.js` + tests — debounce, slugify, formatINR, groupBy.
- `python/utilities.py` + tests — slugify, chunked, toy retriever, overall IELTS band.
- `sql/queries.sql` + `run_queries.py` — parameterised-style queries on SQLite demo data.

Run: `node --test 'code-snippets/javascript/*.test.js'` · `python3 -m unittest discover -s code-snippets/python -p 'test_*.py'` · `python3 code-snippets/sql/run_queries.py`
