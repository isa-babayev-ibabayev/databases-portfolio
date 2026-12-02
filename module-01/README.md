
# Module 01 — Introduction & Local-First Foundations

## Learning Goals

### Learning Goal 1 — Understand how the class works

**Learning goal:** Explain how this class works — the CBL/PBL philosophy, the portfolio-based **project work** assessment, and the "moving bar" of a first-time course.

**Evidence:**
- [Portfolio README](../README.md) — documents the module-based portfolio and its practical learning purpose.
- [Story Seed and course context](story-seed.md) — records my initial skills and expectations and explains CBL/PBL, the portfolio assessment model, Task Pods, checkpoints, the "moving bar," and responsible AI use.
- [Reflection 01](../Reflections/ref01.md) — records my personal learning, challenges, peer interaction, and intended improvements.

### Learning Goal 2 — Set up a safe GitHub portfolio

**Learning goal:** Set up your personal GitHub portfolio from the course template, with a clean first commit and a `.gitignore` that keeps databases and secrets out of Git.

**Evidence:**
- [Portfolio README](../README.md) — shows the personalized HSBI Databases portfolio structure and module links.
- [.gitignore](../.gitignore) — excludes databases, generated data, virtual environments, caches, and `.env` secrets.
- [Initial portfolio commit](https://github.com/isa-babayev-ibabayev/databases-portfolio/commit/1b4dabc1a35eb0a7b19ee6cd6458ff862b69590f) — records the clean starting structure.

### Learning Goal 3 — Build a reproducible database toolchain

**Learning goal:** Set up the entire toolchain reproducibly with **`uv`** — one fixed Python plus SQLite, DuckDB, Datasette, and more — on Windows, macOS, or Linux, and verify it.

**Evidence:**
- [Dependency configuration](../pyproject.toml) — declares Python and the required database tools.
- [Environment lockfile](../uv.lock) — locks resolved dependency versions for reproducible installation.
- [Tool verification output](uv-check-output.txt) — records the Python, SQLite, DuckDB, Datasette, sqlite-utils, Pydantic, and SQLAlchemy versions.

### Learning Goal 4 — Compare embedded and client/server databases with measurements

**Learning goal:** Explain — with a measurement, not a slide — the difference between an **embedded** database and a **client/server** database, and why most local apps should not run a server.

**Evidence:**
- [Telemetry analysis](telemetry-analysis.md) — measures the SQLite workload and uses those results to explain when an embedded database is appropriate, while comparing client/server characteristics conceptually.
- [Recorded telemetry query results](telemetry-query-results.txt) — contains the executed query outputs and measured timings.

### Learning Goal 5 — Load and query real SQLite data with bound parameters

**Learning goal:** Load real rows into SQLite and query them from Python using **bound parameters**.

**Evidence:**
- [Python telemetry loader](load_telemetry.py) — creates the SQLite table and loads reproducibly generated synthetic CSV rows with five `?` bound parameters.
- [Parameterized Python SELECT](parameterized-select.py) — opens the existing database in read-only mode and uses `WHERE machine = ?` with the machine value supplied separately.
- [Recorded parameterized SELECT result](parameterized-select-results.txt) — proves that the Python query returned 57,600 rows for `cnc-02`.
- [Telemetry queries](telemetry-queries.sql) — contains the SQL used to aggregate and filter the imported rows.
- [Recorded telemetry query results](telemetry-query-results.txt) — proves the queries executed against 172,800 imported rows.

In Python's `sqlite3` API, `?` is a placeholder. The value is passed separately as a tuple, so it is handled as data rather than being concatenated into the SQL text. This is safer for user-provided values and also makes the query easy to reuse.

### Learning Goal 6 — Verify LLM-generated SQL before trusting it

**Learning goal:** Take a first LLM-generated query, run it, and begin the habit that defines this course: **verify before you trust**.

**Evidence:**
- [AI-generated SQL](task7-ai-query.sql) — preserves the query that was tested.
- [AI verification report](task7-ai-verification.md) — records the prompt, results, boundary checks, limitations, and verification reasoning.
- [Query-plan output](task7-plan.txt) — proves that `EXPLAIN QUERY PLAN` was used to inspect execution.
- [Reconstructed boundary-test SQL](task7-boundary-verification.sql) and [recorded results](task7-boundary-verification.txt) — preserve the exact reproducible predicates added during the final verification pass.

## What I Plan to Explore

I want to learn how databases work, how to write SQL queries, and how SQLite can be used to analyze industrial production data.

[Read my Story Seed, initial skills, and course expectations](story-seed.md)

## Practical Tasks

- **Task 1 — Portfolio setup**
  - [x] Repository created from the course template, personalized, committed, and protected by `.gitignore`.
  - [ ] Human confirmation: a possible instructor account is listed in private GitHub settings, but its identity must be confirmed before access is claimed as verified.
- **Task 2 — Git and Markdown**
  - [x] Commits, Markdown links, remote Task Pod collaboration, and reciprocal GitHub peer reviews are documented.
  - [ ] The original in-person neighboring-pod jigsaw is not claimed because I did not attend that classroom session.
- [x] **Task 3 — Install database tools** — locked dependencies and saved version output are present.
- [x] **Task 4 — SQLite shell** — original output, dump, personal explanation, and a clearly dated supplemental command transcript are present.
- [x] **Task 5 — SQL Island** — completion certificate and written answers are present. The separate historical in-game progress screenshot requested by the workbook was not found.
- [x] **Task 6 — Machine telemetry** — reproducible synthetic telemetry, import code, queries, measurements, and saved results are present.
- [x] **Task 7 — AI-assisted SQL verification** — query, results, plan, exact reconstructed boundary SQL, and limitations are documented.

The unchecked items above require genuine student confirmation rather than technical reconstruction. They are not claimed as completed here.

## Evidence and Results

The sections below link to the saved commands, query results, measurements, explanations, certificate, and verification evidence for the completed technical tasks.

## Reflection

[Reflection 01](../Reflections/ref01.md) records what I learned, the difficulties I encountered, my peer-review experience, and how I verified the technical results. A separate [technical Module 1 reflection](reflection.md) provides additional implementation detail.

## Task Pod and useful links

### My Task Pod

Although I did not attend the original Module 1 classroom session, I collaborated remotely with my Task Pod partner, Tunay Daldaban, through an online meeting to work on Module 1. We also reviewed each other's GitHub portfolios and exchanged technical feedback. Our reciprocal peer reviews are documented in GitHub Issues. This remote collaboration is not presented as the in-person neighboring-pod jigsaw.

- Task Pod member: [Tunay Daldaban](https://github.com/tunaydaldaban-beep/databases-portfolio)
- Tunay reviewed my Tasks 6 and 7 in [my Module 1 peer-review issue](https://github.com/isa-babayev-ibabayev/databases-portfolio/issues/1).
- I reviewed Tunay's Module 1 SQL and verification evidence in [his Module 1 peer-review issue](https://github.com/tunaydaldaban-beep/databases-portfolio/issues/1). I explicitly noted that I had not rerun his full dataset.
- The available evidence does not document a specific implementation-task division. Because I was absent from the original classroom session, I do not claim participation in its neighboring-pod jigsaw.

### Course and portfolio links

- [My portfolio homepage](../README.md)
- [Official course syllabus](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/syllabus.md)
- [Official Module 1 workbook](https://github.com/iotempire/iotempire-teaching/blob/main/full-classes/hsbi-databases-10d/modules/01-introduction-and-local-first.md)
- [My toolchain verification script](../uv-check.py)
- [My toolchain verification results](uv-check-output.txt)

### Contributions and peer review

**My completed work:** I created and configured my personal GitHub portfolio, installed the required database software, and verified the Python 3.14 environment.

**Pod collaboration:** I was absent from the original Module 1 classroom session, but Tunay and I collaborated remotely through an online meeting and provided reciprocal reviews through GitHub Issues. The preserved evidence does not establish a specific division of implementation tasks, and this online collaboration is not claimed as the classroom neighboring-pod jigsaw.

**Peer review:** Tunay reviewed my saved Task 6 and Task 7 evidence, and I reviewed Tunay's saved Module 1 SQL, query results, AI-verification report, and Python analysis.

**Peer-review evidence:** [Module 1 — Task Pod Peer Review (GitHub Issue #1)](https://github.com/isa-babayev-ibabayev/databases-portfolio/issues/1). Tunay Daldaban reviewed the Task 6 telemetry analysis and Task 7 SQL and verification evidence, confirmed their consistency with the saved outputs, and noted that he did not rerun the database queries independently.

**Reciprocal-review evidence:** [Tunay's Module 1 — Task Pod Peer Review (GitHub Issue #1)](https://github.com/tunaydaldaban-beep/databases-portfolio/issues/1). My review found no major SQL problems in the documented evidence and clearly stated that I had not rerun his full dataset.

## Task 4 - SQLite shell reflection

I found the `.dump` command especially useful because it exports a database into SQL statements, allowing me to rebuild the database without uploading the original database file.

I also learned that `.tables` lists tables, `.schema` displays their structure, and `.timer on` measures query execution time. The [original saved shell output](shell-tour.txt) and [original SQL dump](tour.sql) are preserved. A [supplemental command script](shell-tour-supplement.sql) and [genuine execution transcript](shell-tour-supplement.txt), produced after the original session in a disposable in-memory database, demonstrate `.help`, `.tables`, `.schema`, `.mode column`, `.headers on`, `.timer on`, a query, and `.dump` together.

For my CNC vibration example, the highest measurements were 1.2 for cnc-01 and 2.4 for cnc-02. The preserved original shell output records a real query time of 0.005283 seconds.

## Task 5 - SQL Island

I completed the SQL Island learning game and received a Certificate of Completion.

[Read my SQL Island reflection and view my locally preserved certificate](sql-island.md)

## Task 6 - CNC Telemetry Database

I reproducibly generated and analyzed 172,800 synthetic CNC telemetry measurements using Python and SQLite.

[Read my Task 6 analysis and query results](telemetry-analysis.md)

## Task 7 - AI-Assisted SQL Verification

I generated, executed, profiled, and verified a SQL query using ChatGPT.

[Read my Task 7 verification report](task7-ai-verification.md), including the newly reconstructed exact boundary predicates and their independently rerun results.

## Human confirmation still required

The technical evidence is complete. A possible instructor account is listed in private GitHub settings, but its identity still requires student confirmation; no private access details are published here. The following historical matters are not claimed beyond the available evidence:

- The exact online-meeting date, discussion details, and implementation-task division are not documented and are therefore not claimed.
- No participation in the in-person neighboring-pod discussion is claimed because I did not attend the original Module 1 classroom session.
- Whether a separate historical SQL Island gameplay-progress screenshot exists outside this repository. Game completion itself is verified by the certificate.

## Final Module 1 Reflection

[Read my final Reflection 01](../Reflections/ref01.md)

[Read the supplementary technical reflection](reflection.md)
