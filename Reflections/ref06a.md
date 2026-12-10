# Reflection 06a — The Analytical Engine

## Take-away

The main thing I learned from Module 6a is that there is no database engine that is simply “the fastest” for every workload. The same two-million-row dataset behaved very differently depending on what we asked the database to do. For the analytical queries, DuckDB working with Parquet was around 78.67× and 94.43× faster than SQLite. However, for 1,000 individual inserts and lookups, SQLite was much faster than DuckDB.

For me, the important lesson is to choose the database engine based on the workload. SQLite is a better choice for operational and row-by-row work, while DuckDB is much stronger for large analytical scans and aggregations. My advice after this module would be not to choose a database only because it is popular or fast in one benchmark. First, measure the real workload and then decide.

## What was good?

One part I found useful was that we did not only compare execution times. We also checked whether SQLite and Parquet actually contained the same data before trusting the benchmark results.

The two-million-row datasets were compared using row count, total part price, total job ID sum, date range, schema information and NULL checks. I think this was important because a fast query is meaningless if the two systems are processing different data.

I also liked the idea of using several benchmark runs instead of trusting one timing. The tests used warm-up runs, five interleaved measurements, medians and min–max ranges. This gave a much more realistic comparison than running each query only once.

## What was difficult?

One technical difficulty in this module was the difference in `strftime` syntax between SQLite and DuckDB.

The provisional workbook used the DuckDB-style argument order for SQLite as well. In SQLite, this caused the month values to become `NULL` instead of producing the expected result. The equivalent SQLite form had to use:

`strftime(format, date)`

instead of the DuckDB-style order.

This was a useful example for me because the SQL looked very similar in both systems, but the same-looking function did not behave the same way. It showed me that when comparing two database engines, I should not assume that every SQL function has exactly the same syntax or semantics.

## Exploration and show stoppers

One result that surprised me was the difference between adding 90 days, 91 days and one calendar month. They sound similar, but they do not always produce the same dates because months do not all contain the same number of days.

Another interesting result was the Parquet compression experiment. Using Zstandard reduced the Parquet file size by about 41.15%. However, the smaller file was slightly slower in the warm aggregate test. This showed me that smaller storage does not automatically mean a faster query.

I also expected DuckDB `executemany` to improve the row-by-row insertion result more strongly, but on this machine it did not improve the median. That result helped reinforce the main idea of the module: DuckDB is designed for analytical workloads, not repeated transactional statements.

A question I would still find interesting is how these results would change with a much larger dataset, for example 100 million or 200 million rows, especially for Parquet compression and row-group statistics.

## Interaction with peers and instructors

I do not have a preserved record of the six nearest-pod discussions from this Module 6a session, so I do not want to invent details that were not documented.

The discussion questions are preserved in `duckdb-notes.md`, and they helped structure the important topics of the module, such as why the row count becomes two million, how to prove that Parquet contains the same data, why DuckDB wins analytical scans, and where DuckDB becomes the wrong tool.

If I discuss these results again with classmates, I would especially compare the benchmark ratios because different laptops, DuckDB versions and system loads can produce very different timings even when the overall conclusion is the same.

## How did you verify AI suggestions?

I did not want to accept AI-generated explanations only because they sounded correct. The technical claims were checked using the actual database files and scripts.

SQLite and Parquet were compared using row counts, aggregate sums, date ranges and NULL checks. The benchmark results were based on multiple interleaved runs instead of one measurement. Query plans were also captured so that the performance difference could be connected to what each engine was actually doing.

For example, DuckDB's `EXPLAIN ANALYZE` showed that the Parquet scan processed two million rows but only projected the four columns needed for the aggregate query. SQLite's plan showed a scan of the row-oriented table and temporary B-tree work for grouping.

Automated tests were also used to check the technical evidence. This helped me treat AI explanations as ideas to verify rather than final answers to trust automatically.

## Help and extra work

In addition to the core comparison between SQLite and DuckDB, several extra technical experiments were completed.

The date arithmetic was tested with fixed 90-day shifts, 91-day shifts and one-month shifts. Parquet compression was compared using Zstandard, and the compressed file was about 41.15% smaller than the original Parquet file.

The refresh process was also tested so that the analytical copy could be rebuilt and checked against SQLite. The checks compared row counts and logical values, and a deliberate mismatch was tested to make sure the verification failed correctly instead of silently publishing incorrect data.

For me, this extra work made the module more practical because it moved the idea from “DuckDB is faster for analytics” toward a more realistic question: how do we create, validate, refresh and trust an analytical copy without damaging the operational database?
