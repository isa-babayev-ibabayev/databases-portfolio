# Module 4 — Integrity Notes

## Learning Goals

1. Enforce entity, referential, and domain integrity with SQLite constraints.
2. Derive a value with a generated column and verify its calculation.
3. Use triggers for vibration alarms and value-change audit records.
4. Implement replay-safe DML and UPSERT ingestion.
5. Explain and demonstrate realistic access controls for a file database.

## Study Sources

- [Official HSBI Module 4 workbook](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/04-integrity-constraints-and-triggers.md)
- [SQLite CREATE TABLE documentation](https://www.sqlite.org/lang_createtable.html)
- [SQLite STRICT tables](https://www.sqlite.org/stricttables.html)
- [SQLite foreign keys](https://www.sqlite.org/foreignkeys.html)
- [SQLite generated columns](https://www.sqlite.org/gencol.html)
- [SQLite CREATE TRIGGER documentation](https://www.sqlite.org/lang_createtrigger.html)
- [SQLite UPSERT documentation](https://www.sqlite.org/lang_upsert.html)
- [SQLite URI filenames](https://www.sqlite.org/uri.html)
- [Python `sqlite3` documentation](https://docs.python.org/3/library/sqlite3.html)
- [Microsoft `icacls` documentation](https://learn.microsoft.com/windows-server/administration/windows-commands/icacls)

## Entity Integrity

`sensor_id`, `reading_id`, `alarm_id`, and `audit_id` are `INTEGER PRIMARY KEY`
columns. Duplicate explicit identifiers are rejected. Composite uniqueness on
`sensor(machine_id, metric)` prevents two definitions for the same machine and
measurement, while the unique index on `reading(sensor_id, ts)` is the natural
key used for replay-safe ingestion.

## Referential Integrity

`reading.sensor_id` and `alarm.sensor_id` reference `sensor.sensor_id`. The
ingestion connection explicitly executes and verifies `PRAGMA foreign_keys=ON`
because SQLite enforcement is a per-connection setting. The missing sensor 99
fixture fails with `FOREIGN KEY constraint failed`; the transaction rolls back
the valid row that precedes it. `PRAGMA foreign_key_check` returns no rows after
the normal import.

## Domain Integrity

`NOT NULL` protects required fields. `CHECK` limits metrics, requires a positive
interval, and limits values to -273.15 through 5000 inclusive. These rules
reject tested nonsense such as metric `bogus`, value `9000`, and interval 0,
but they cannot establish full physical plausibility: `4500` passes the broad
range, and an empty `machine_id` currently passes `NOT NULL`. Timestamp syntax
is also not validated beyond requiring a text value.

## STRICT Tables

All main tables are `STRICT`. SQLite 3.50.4 rejected `hot` in the `REAL` value
column, but accepted the numeric string `42.5` and stored it as type `real`.
`STRICT` therefore prevents values that cannot be losslessly converted; it does
not mean that any input whose original representation was text is rejected.

## Generated Columns

`reading.energy_j` is a virtual generated column defined as
`value * interval_s`. The seed row calculates 41.5 × 1 = 41.5, a row with value
2.5 and interval 4 calculates 10.0, and a direct INSERT into the generated
column is rejected. The name comes from the assignment, but the physical unit
is only joules if `value` is power in watts and `interval_s` is seconds; for
temperature or vibration the expression is a derived value, not energy.

SQLite calculates a `VIRTUAL` generated column when the row is read, so it uses
less table storage but repeats the calculation during reads. A `STORED` column
is calculated when the row is written and retained in the table, trading more
storage and write work for less calculation during later reads. This project
keeps the workbook's `VIRTUAL` implementation unchanged.

## Triggers

`trg_vib_alarm` runs after a reading INSERT and creates an alarm only when its
sensor metric is `vib_rms` and its value is greater than 2.0. Tests cover 2.7,
the exact 2.0 boundary, a high temperature, a rejected invalid value, and
transaction rollback. `trg_reading_audit` stores the reading identifier plus
old and new values after `UPDATE OF value`. As written for the baseline task it
also records no-op updates.

The alarm trigger is intentionally the assigned INSERT-only version. An UPSERT
that takes its UPDATE branch can cross from 1.0 to 3.0 without creating an
alarm, although it creates an audit row. This is a documented coverage gap,
not evidence that threshold-crossing updates are protected.

## UPSERT and Idempotent Ingestion

The natural key `(sensor_id, ts)` selects the conflict target. The assigned
UPSERT is preserved in [`upsert-demo.sql`](upsert-demo.sql), while
[`ingest.py`](ingest.py) adds a `WHERE` clause so identical values do not cause
a redundant UPDATE and audit record. It parses the CSV, uses bound parameters
with `executemany`, enables foreign keys, and commits the batch atomically.
After two imports there were four readings, zero duplicate keys, one audit row,
and one alarm row. The negative fixture exited with code 3 and left those
counts unchanged.

## Access Control in SQLite

The `machine_health` view supplies a smaller reporting interface but is not a
permission boundary. URI `mode=ro` and `PRAGMA query_only=ON` both allowed
SELECT and rejected DELETE in the disposable test database. On Windows, NTFS
ACLs replace the workbook's Unix `chmod` example. A controlled `icacls` test on
a newly created Temp database denied only write-data and append-data rights.
Reading still worked, while a `mode=rw` connection with `query_only = 0`
rejected DELETE. The original ACL was restored exactly, a write worked again,
and the disposable directory was removed. Details and the PostgreSQL comparison
are in [`access-control.md`](access-control.md).

## Task A — Unconstrained vs Constrained Database

The unconstrained table accepted `9000`, text `hot` in a `REAL`-affinity
column, unsupported metric `bogus`, value `-500`, and an all-NULL row. The
constrained `STRICT` table rejected each applicable invalid case through type,
domain, mandatory-value, key, or uniqueness enforcement. A separate comparison
proved that `CHECK(value > 0)` accepts NULL because the expression is unknown,
whereas `NOT NULL CHECK(value > 0)` rejects it. Full output is in
[`constraint-results.txt`](constraint-results.txt).

## Task B — Pod Discussion

**Participants:**

- Isa Babayev
- Sebastian Emmanuel Soon — [Sebastian's Database Portfolio](https://github.com/Emannual20/databases-portfolio)

During Module 4, Sebastian and I compared our understanding and results
concerning constraints, invalid data, UPSERT, and triggers.

One result that surprised me was that an unconstrained SQLite table accepted a
temperature value of `9000`. We also discussed how text such as `"hot"` could
enter an unsafe table but be rejected when appropriate `STRICT` typing and
constraints were used.

We discussed the difference between `CHECK` and `NOT NULL`. A particularly
important point was that a `CHECK` constraint by itself is not equivalent to
`NOT NULL`. This helped us understand why several integrity mechanisms may need
to work together.

We also discussed replay-safe ingestion with UPSERT. In my test, importing the
same CSV data twice did not create duplicate readings, demonstrating why an
appropriate natural or unique key together with `ON CONFLICT` is useful for
edge ingestion.

Another topic was trigger behavior. A vibration reading of `2.7` crossed the
configured `2.0` threshold and caused the alarm trigger to create an alarm.

We also discussed trigger cost. In my benchmark, inserting 10,000 readings took
longer when the alarm trigger was enabled because the trigger also created
approximately 5,000 alarm rows.

One particularly interesting limitation was the interaction between UPSERT and
the alarm trigger. If an existing vibration reading changes through the UPSERT
update path, for example from `1.0` to `3.0`, an alarm trigger defined only as
`AFTER INSERT` does not handle that update case.

We discussed that an additional appropriate `UPDATE` trigger could be
investigated if alarm generation is also required when an existing value is
changed.

### What surprised us?

An unconstrained database can accept values that clearly do not make sense for
the intended domain. Examples included an extreme value such as `9000` and an
incorrect type such as `"hot"`.

### Which constraint was difficult?

We discussed the distinction between `CHECK` and `NOT NULL`. The important
lesson was that domain validation and missing-value validation are separate
concerns.

### What did we agree on?

We agreed that database-level constraints are important because application
code should not be the only layer protecting data. We also agreed that:

- UPSERT is useful for replay-safe ingestion;
- triggers are useful for automatic database-side actions;
- trigger behavior must be tested rather than assumed;
- triggers may impose a measurable performance cost.

### What remains unresolved or worth investigating?

An interesting follow-up is how alarm behavior should work when an existing
reading is modified through the UPSERT update path. An additional `UPDATE`
trigger is one possible design to investigate.

### What I learned

The discussion helped me connect constraints, UPSERT, and triggers as different
layers of data protection. Comparing the results with Sebastian also made it
clearer that database rules need both correctness testing and performance
testing.

## Questions Asked to AI and Verification

1. **Can CHECK alone reject NULL?** Testable claim: it cannot when the
   expression evaluates to NULL. Observed: `check_only` accepted NULL, while
   `check_and_not_null` rejected it. Support: `constraint-results.txt` and the
   automated test.
2. **Does STRICT reject every numeric string for REAL?** Testable claim: a
   losslessly convertible numeric string is accepted. Observed: `42.5` was
   stored as `real`; `hot` was rejected. Support: the constraint harness and
   tests.
3. **When is the alarm trigger necessary?** Testable claim: an INSERT trigger
   can produce an atomic alarm without application code. Observed: inserting
   vibration 2.7 created one alarm, while rollback removed both reading and
   alarm. Support: trigger demo and tests.
4. **What differs between BEFORE and AFTER triggers?** Testable claim: BEFORE
   can abort invalid work and AFTER can observe successful work. Observed: the
   optional negative insert raised `ABORT` and produced no AFTER log; a valid
   insert produced both rows. Support: `trigger-stretcher.md`.
5. **Are foreign keys automatically enforced on every SQLite connection?**
   Testable claim: the application must enable and verify them per connection.
   Observed: `ingest.py` enables the PRAGMA, sensor 99 fails, and the automated
   suite confirms the setting. Support: ingestion output and tests.

## Difficulties and Solutions

The largest interaction issue was that UPSERT UPDATE branches activate the
audit trigger but not the INSERT-only alarm trigger. The implementation keeps
the assigned trigger, tests the gap explicitly, and avoids redundant no-op
audit rows with a conditional UPSERT. Another issue was testing permissions on
Windows safely; URI read-only mode and `query_only` were exercised, while ACLs
were changed only on a newly created Temp database and restored in a guaranteed
cleanup block. No repository, OneDrive, home-directory, or existing database
permission was changed.

## Key Takeaways

Integrity needs overlapping controls: keys identify rows, foreign keys protect
relationships, domain constraints limit values, and transactions keep batches
atomic. `STRICT`, generated columns, triggers, UPSERT, views, and read-only
connections each solve a narrower problem and each has boundaries that should
be tested. Reproducible negative cases are stronger evidence than a schema
listing alone.
