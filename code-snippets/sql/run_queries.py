"""Run queries.sql against in-memory SQLite and print results."""
import pathlib, sqlite3
sql = pathlib.Path(__file__).with_name('queries.sql').read_text()
conn = sqlite3.connect(':memory:')
cur = conn.cursor()
for statement in [s.strip() for s in sql.split(';') if s.strip() and not s.strip().startswith('-- Demo')]:
    # strip leading comment lines
    lines = [l for l in statement.splitlines() if not l.strip().startswith('--')]
    stmt = '\n'.join(lines).strip()
    if not stmt:
        continue
    cur.execute(stmt)
    if cur.description:
        print(cur.fetchall())
print('SQL OK')
