-- Demo schema + queries. Always use parameterised queries in real apps;
-- never build SQL by string concatenation with user input.
CREATE TABLE lessons (id INTEGER PRIMARY KEY, title TEXT, category TEXT, xp INTEGER);
INSERT INTO lessons VALUES
  (1, 'Emergency fund', 'finance', 10),
  (2, 'Present simple', 'english', 10),
  (3, 'HTML structure', 'coding', 15),
  (4, 'Needs vs wants', 'finance', 10);
-- Lessons per category
SELECT category, COUNT(*) AS lessons, SUM(xp) AS total_xp
FROM lessons GROUP BY category ORDER BY total_xp DESC;
-- Top lesson by XP
SELECT title, xp FROM lessons ORDER BY xp DESC LIMIT 1;
