# Module 6b Project-Ticket Candidates

These are reproducible candidates, not a claim that a final project was selected.

## Candidate A — Maintenance planner: recurring failures and part demand

- **Person/role:** maintenance planner at a small factory.
- **Problem:** recurring machine failures and future spare-part demand are difficult to see
  from isolated work orders.
- **First query:** rank machines by repeat maintenance jobs and total parts used per month.
- **Reproducible data source:** the repository's Module 2 corrected maintenance schema and
  deterministic fixture/test data; expand only with a documented seeded generator.
- **Decision enabled:** which machine and part family should be investigated or stocked first?

## Candidate B — Production engineer: trustworthy telemetry anomalies

- **Person/role:** production engineer responsible for sensor quality.
- **Problem:** duplicate, late, or invalid readings can make an alert or dashboard misleading.
- **First query:** list sensors and hourly windows with duplicate natural keys, missing expected
  intervals, or values outside the configured range.
- **Reproducible data source:** Module 4 ingestion fixtures and audit log, plus a seeded extension
  that preserves `(sensor_id, ts)` as the natural key.
- **Decision enabled:** which data pipeline or sensor requires intervention before analysis?

## Candidate C — Operations manager: fresh month-end performance report

- **Person/role:** operations manager comparing factory lines.
- **Problem:** the operational database is slow for large report scans, while a stale snapshot
  can produce a fast but incorrect report.
- **First query:** compare monthly output and average sensor value by site, with snapshot age and
  source row-count reconciliation shown alongside the result.
- **Reproducible data source:** Module 6a's deterministic `prepare.py` history builder and
  `refresh.py` export/validation workflow.
- **Decision enabled:** which line should receive process-improvement attention, and is the
  evidence fresh enough to trust?

## Homework completeness

Each candidate provides the required role, decision problem, first query, and reproducible data
source. The workbook requires one good candidate paragraph and states that three candidates are
better. Choosing which candidate becomes the later final project is a project-kickoff decision,
not missing Module 6b homework evidence.
