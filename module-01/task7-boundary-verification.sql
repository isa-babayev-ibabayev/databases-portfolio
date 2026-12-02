-- Supplemental verification reconstructed on 2026-12-02.
-- These statements reproduce the original saved counts but are not claimed
-- to be a verbatim transcript of the original classroom execution.

.headers on
.mode column

SELECT 'Exactly at 18:00:00' AS test,
       COUNT(*) AS rows
FROM readings
WHERE time(ts) = '18:00:00';

SELECT 'After 18:00:00 each day' AS test,
       COUNT(*) AS rows
FROM readings
WHERE time(ts) > '18:00:00';

SELECT 'After fixed timestamp' AS test,
       COUNT(*) AS rows
FROM readings
WHERE ts > '2026-01-05 18:00:00';
