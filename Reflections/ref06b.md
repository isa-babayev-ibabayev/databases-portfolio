# Reflection 06b — Polyglot Persistence & the Decision

## Take-away

The main lesson I took from Module 6B is that choosing a database is not about finding one engine that is “best” for everything. Different workloads need different storage shapes and different trade-offs.

For example, the month-end analytical workload from Module 6A worked much better with DuckDB and Parquet, but Module 6B showed that operational data, JSON metadata and session-state lookups have different requirements. I learned that the decision should be based on the workload, the failure modes and actual measurements rather than only on the name of the technology.

If Kortmann could use only one engine, I would choose SQLite because it can support most of the operational workloads with relatively low complexity. The main compromise would be analytical reporting, where DuckDB and Parquet performed much better.

## What was good?

I found the JSON experiment useful because it showed that semi-structured data does not always require a separate document database.

The vendor metadata could stay inside SQLite as JSON while still being checked with `json_valid`. I could also query fields using `json_extract` and expand JSON objects using `json_each`.

The expression-index experiment was especially useful. The query using exactly the indexed expression used the index, while the `->>` version produced the same logical result but caused a table scan. This helped me understand that two SQL expressions can give the same answer but still lead to different query plans.

I also liked the decision-record exercise because it forced each engine choice to have evidence, a cost and a consequence if the data becomes unavailable or stale.

## What was difficult?

One difficult part was separating the ideas of ACID, BASE and CAP.

At first, these terms can sound like three competing database features, but I understood that they describe different problems. ACID describes transaction guarantees. BASE describes a different consistency approach often used in distributed systems, and CAP becomes important when a distributed system experiences a network partition.

Another important point was that CAP does not simply mean “choose any two of three.” During a partition, the important trade-off is between consistency and availability.

The JSON expression-index behavior was also not obvious to me. I might have expected `json_extract(meta, '$.vendor')` and `meta ->> 'vendor'` to use the same index because they return the same vendor value. The query plans showed that SQLite treats them as different expressions for index matching.

## Exploration and show stoppers

The key-value benchmark gave me an interesting result.

For 20,000 records, the saved measurements showed that SQLite was much faster for writing the session records, while `shelve` was faster for the repeated key lookups. This showed me that even a very simple key-value store can perform well for one narrow access pattern.

However, performance was not the only reason for my final choice. SQLite can also query across session records using SQL, filtering and aggregation. With `shelve`, the application mainly retrieves values by key and would need additional application logic for these kinds of questions.

The SQLite concurrency fallback also demonstrated another limitation. With two independent SQLite connections, one connection started `BEGIN IMMEDIATE` and the second writer received `database is locked`. After the first transaction committed, the second operation could be retried successfully.

This helped me understand that concurrency is not only about whether a database supports multiple connections. The locking model and the way the application handles waiting or retries are also important.

## Interaction with peers and instructors

I compared my published Module 6B decision record with Sanjay’s published Module 6B work. We made similar workload-based choices, especially using SQLite for operational work and separating analytical reporting. This was a documented portfolio comparison; I do not have a preserved record of a separate live peer-defence conversation.

The decision record is technically complete and contains the questions that should be defended, such as which choice duplicates data, what happens when two users write at the same time and which workload has weak evidence.

The most useful comparison point was the choice of SQLite for dashboard sessions. The key-value benchmark shows that `shelve` can be faster for simple lookups, while SQLite offers stronger querying possibilities and a more general data model.

## How did you verify AI suggestions?

For this module, I think it was important not to accept an explanation only because it sounded technically correct.

The JSON behavior was checked using real SQLite queries and `EXPLAIN QUERY PLAN`. The indexed `json_extract` expression produced an index search, while the alternative `->>` expression produced a scan even though both returned the same logical results.

The key-value comparison was also based on measured results instead of only theoretical claims. The test used the same 20,000 session keys and values for both `shelve` and SQLite.

The concurrency fallback was checked using two independent SQLite connections, and the result showed the locking behavior directly.

Automated tests were also used to verify the technical implementation. This helped me use AI as support for explanations while still checking important claims against executable evidence.

## Help and extra work

In addition to the basic tasks, the Module 6B portfolio contains a reproducible SQLite concurrency fallback because the shared PostgreSQL classroom activity could not be claimed without authentic evidence.

The JSON implementation also checks invalid JSON instead of only demonstrating valid examples, and the query plans are compared to show whether the expression index is actually used.

For the key-value comparison, the generated `sessions*` files are ignored so that temporary benchmark data is not committed to the repository.

I also completed the project ticket by defining possible users or roles, their problems, a first database query and the source of the required data.

Overall, Module 6B helped me see database design more as a decision process. Instead of asking “Which database is best?”, I now think the better question is: “Which workload am I solving, what evidence supports this choice, and what cost am I accepting?”

## Peer-defence evidence

I compared my Module 6B decision record with Sanjay’s published Module 6B work. We made similar workload-based choices, especially using SQLite for operational work and separating analytical reporting. I do not have a preserved record of a separate live peer-defence conversation, so I am only recording the documented comparison.

## Post-defence decision

After comparing the two records, I kept my existing choices. The main trade-off remains the session-state row: `shelve` was faster for exact-key reads, while SQLite provides SQL filtering, aggregation, and a more general operational data model.
