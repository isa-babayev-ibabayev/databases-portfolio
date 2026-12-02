-- Supplemental verification performed after the original Module 1 session.
-- Run with: sqlite3 -echo :memory: < module-01/shell-tour-supplement.sql

.print === Supplemental SQLite shell verification ===
.print Performed: 2026-12-02
.print Database: disposable in-memory database
.help
.headers on
.mode column
.timer on
CREATE TABLE reading(machine TEXT, vib REAL);
INSERT INTO reading VALUES
  ('cnc-01', 1.2),
  ('cnc-02', 2.4),
  ('cnc-01', 0.9);
.tables
.schema reading
SELECT machine, MAX(vib) AS peak
FROM reading
GROUP BY machine
ORDER BY machine;
.dump
.quit
