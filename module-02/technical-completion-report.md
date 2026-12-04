# Module 2 technical completion report

## A. Executive summary

The mandatory technical work is complete and reproducible. The repository now
contains the supplied legacy fixture, four ER exercises, a corrected conceptual
model, executable cardinality and integrity audits, Pydantic 2 models,
SQLAlchemy 2 tables, generated SQLite DDL, and 12 automated tests. A fresh
rebuild reproduced all five intended defects and all tests passed.

The optional EER and Mermaid stretchers were also attempted. Later portfolio
updates added the study log, Reflection 02, Task Pod study, a student-reported
neighboring-pod discussion, and reciprocal GitHub peer reviews. Task C remains
partial because the notes do not establish the full study-log/four-sketch
walkthrough or joint diagram selection. A genuine Discord post containing the
WorkOrder–Part diagram and a technically specific explanation was verified on
4 December 2026 and is now preserved in the portfolio.

### Current collaboration clarification — 4 December 2026

This note supersedes the earlier current-status assessment without rewriting
the historical audit. The student later confirmed that the Task Pod study with
Tunay Daldaban consisted of two separate 15-minute segments, for a reported
total of 30 minutes. The student also supplied notes from a separate online
neighboring-pod discussion involving Isa Babayev, Tunay Daldaban, and Habiba
Darwish. The notes support a topical exchange and five agreed learning points,
but the meeting itself was not independently observed. Habiba's supplied
repository URL was not publicly accessible during this audit. Evidence of a
jointly selected ER image was not available. The later Discord publication was
verified at its direct message URL; it proves the post, author, date, caption,
image, and channel, but not joint selection by both pods.

### Current clarification — 3 December 2026

This clarification supersedes outdated status statements in the original
October report without erasing its historical record. The shared
`PART_NUMBER_PATTERN` now validates both `Part.part_no` and every
`MaintenanceJob.part_nos` entry. The 12-test suite rejects `P-ABC`, `P-`, and
`INVALID` while accepting `P-1001`, `P-1002`, and `P-1003`. The generated DDL
is unchanged because this correction is application-level validation.

SQLite enforces the declared keys, foreign keys (when the connection hook
enables them), uniqueness, required values, and the nonnegative-price check. It
does not independently enforce the `P-<digits>` text pattern or full calendar
validity. `UNIQUE(technician.name)` is an explicit modeling assumption intended
to prevent duplicate technician identities in this small corrected design; it
is not a business fact established by the legacy schema and should be confirmed
with the domain owner before a production migration.

## B. Repository and environment

| Item | Recorded value |
|---|---|
| Repository | https://github.com/isa-babayev-ibabayev/databases-portfolio |
| Branch | `main` |
| Initial HEAD | `84f5fcb47c271987fe5fec5ab3a2ab31c74f7799` |
| Technical implementation HEAD before this report | `b7f1a8c` |
| First complete report push | `4d9a8f8` on `origin/main` |
| Final delivery commit | See final `git log -1` and delivery response; a commit cannot contain its own hash without changing that hash |
| Push | Succeeded to `origin/main`; this factual status update is pushed in the final delivery commit |
| uv-managed Python | 3.14.5 |
| Python `sqlite3` | 3.50.4 |
| SQLite CLI | 3.53.4 |
| uv | 0.11.16 |
| Pydantic | 2.14.1 |
| SQLAlchemy | 2.1.5 |
| Working directory | `module-02/` |

The obsolete `Module02/` placeholder was removed from `main`; `module-02/` is
the only canonical Module 2 directory.

## C. Preservation of Module 1

`git diff --exit-code -- module-01` returned exit code 0 after the clean-room
audit. No Module 1 file was staged or committed. The only intentional change
outside `module-02/` is one navigation link added to the root `README.md`.
The pre-existing untracked root `main.py` was not staged. Generated `*.db`
files remain ignored.

## D. Requirement-by-requirement comparison

| Professor requirement | Evidence | Verification | Status |
|---|---|---|---|
| Goal 1: reconstruct ER/EER | [er-audit.md](er-audit.md) | Entities, keys, diagram, observed/intended/enforced cardinalities compared | PASS |
| Goal 2: integrity auditing | [integrity-audit.sql](integrity-audit.sql), [integrity-results.txt](integrity-results.txt) | Five queries executed on rebuilt fixture | PASS |
| Goal 3: model decisions | [er-examples.md](er-examples.md) | Four relationship exercises with key choices | PASS |
| Goal 4: code-first contract | [contract.py](contract.py), [corrected-schema.sql](corrected-schema.sql) | Schema built; DDL loaded into SQLite; tests passed | PASS |
| Goal 5: missing rules | [integrity-audit.md](integrity-audit.md) and section H below | Rules allocated to application/database | PASS |
| Task A: references and technical log | [study-log.md](study-log.md) | Official sources checked; Q&A verified experimentally | PASS (technical) |
| Task A: genuine study | [study-log.md](study-log.md) | One hour independent study plus two separately reported 15-minute Task Pod segments; 30-minute total is student-confirmed, not independently timed | PASS / HUMAN CLAIM |
| Task B: four sketches | [er-examples.md](er-examples.md) | Mermaid source reviewed; SQL proof executed | PASS |
| Task B: student can explain diagrams | Study log, reflection, and reciprocal reviews | Written explanations exist; oral performance remains a checkpoint matter | DOCUMENTED |
| Task C: pod exchange and agreed learning | [study-log.md](study-log.md) | Student-supplied notes document a topical exchange and five agreed points; full study-log/four-sketch comparison is not established | PARTIAL / HUMAN CLAIM |
| Task C: joint diagram selection | [study-log.md](study-log.md) | Publication does not by itself prove both pods jointly selected the diagram | HUMAN CONFIRMATION REQUIRED |
| Task C: Discord share and explanation | [study-log.md](study-log.md), [screenshot](pictures/module-02-discord-er-diagram.png) | Authentic post by Isa on 4 December 2026 contains the WorkOrder–Part diagram and an m:n junction-table explanation | VERIFIED COMPLETE |
| Studio 1: reconstruct model | [er-audit.md](er-audit.md) | Counts and token split executed | PASS |
| Studio 2: five defects | Audit SQL/results/analysis | Exact anomalies reproduced | PASS |
| Studio 3: contract | Contract, DDL, tests | 12/12 tests pass | PASS |
| Reflection four questions | [reflection.md](reflection.md) | Technical claims trace to outputs | PASS |
| Personal reflection | [Reflections/ref02.md](../Reflections/ref02.md) | Seven-section reflection is published; personal recollections remain student-owned | COMPLETE / HUMAN CLAIMS |
| Optional 4: EER inheritance | [eer-stretcher.sql](eer-stretcher.sql) | Both schemas executed; expected failures captured | PASS (optional) |
| Optional 5: Mermaid lab | [mermaid-lab.md](mermaid-lab.md) | Three diagrams and round-trip critique prepared | PARTIAL (optional; no CLI render/Discord) |

## E. Files created or modified

| File | Purpose |
|---|---|
| `README.md` | Adds Module 2 navigation only |
| `module-02/README.md` | Evidence index and reproduction commands |
| `baseline.txt` | Initial Git, folder, and environment state |
| `legacy_setup.sql` | Authoritative flawed fixture |
| `cardinality-audit.sql`, `cardinality-results.txt` | Executable relationship evidence and output |
| `integrity-audit.sql`, `integrity-results.txt`, `integrity-audit.md` | Five defects, output, impact, and repairs |
| `sketch-proof.sql`, `sketch-proof-results.txt` | 1:n count and rejected orphan |
| `er-examples.md` | Four required modeling exercises |
| `er-audit.md` | Legacy reconstruction and corrected diagram |
| `contract.py` | Pydantic and SQLAlchemy contract plus DDL CLI |
| `corrected-schema.sql` | Generated corrected SQLite DDL |
| `tests/test_contract.py` | Isolated application and DB tests |
| `test-results.txt` | Original 11-test run plus the later 12-test correction verification |
| `study-log.md` | References, questions, AI checks, diagrams, Task Pod study, neighboring-pod notes, and the remaining Task C limitations |
| `reflection.md` | Completed seven-section Module 2 reflection |
| `eer-stretcher.sql`, `eer-stretcher-results.txt` | Optional inheritance comparison |
| `mermaid-lab.md` | Optional diagram collection and round trip |
| `technical-completion-report.md` | This independent-review handoff |

## F. Commands actually executed

```powershell
git status --short --branch
git log -1 --format='%H%n%h %s%n%ci'
git remote -v
git fetch origin
git rev-list --left-right --count origin/main...HEAD
uv run python --version
uv run python -c "import sqlite3,pydantic,sqlalchemy; ..."
sqlite3 module-02/legacy.db ".read module-02/legacy_setup.sql"
sqlite3 module-02/legacy.db ".read module-02/integrity-audit.sql"
sqlite3 module-02/legacy.db ".read module-02/cardinality-audit.sql"
sqlite3 module-02/sketch-proof.db ".read module-02/sketch-proof.sql"
uv run python module-02/contract.py --database module-02/corrected.db --ddl-output module-02/corrected-schema.sql
sqlite3 :memory: ".read module-02/corrected-schema.sql" ".tables"
uv run python -m unittest discover -s module-02/tests -v
sqlite3 module-02/eer-fresh.db ".read module-02/eer-stretcher.sql"
git diff --exit-code -- module-01
```

The full clean audit used fresh ignored database names
`audit-fresh.db`, `sketch-fresh.db`, `contract-fresh.db`, and
`eer-fresh.db`.

## G. Database audit results

Legacy counts were Machine 4, Part 4, and MaintenanceJob 4.

| Defect | Actual result | Production impact | Correction |
|---|---|---|---|
| Orphan job | job 3 → `cnc-05` | Cannot attach maintenance/site history reliably | Non-null machine FK |
| Duplicate natural key | `P-1003` has 2 copies | Ambiguous updates and duplicate joins | PK/UNIQUE on part number |
| TEXT price | text query omitted both 9.90 rows | Wrong price filters/invoices | Decimal validation, NUMERIC and CHECK |
| Invalid date | `RANDOM-NAME → unknown` | Sorting/age calculations fail | Real date parsing; quarantine bad row |
| Comma list | job 1 vanished; job 2 doubled | Incomplete and duplicated reports | JobPart junction |

Cardinality findings: one job contains two encoded parts, `cnc-01` occurs in
two jobs, there are three technician strings, `P-1001` occurs in two jobs,
and only three of four jobs match a machine. These are observations of the
fixture, not proof of universal business limits.

## H. Data contract and missing business rules

Pydantic models validate positive IDs, required/trimmed strings, `SN-`
prefixes, real calendar dates, nonnegative bounded `Decimal` prices, and
unique structured part lists. A shared pattern validates `P-<digits>` for both
`Part.part_no` and every item in `MaintenanceJob.part_nos`.

SQLAlchemy defines Machine, Technician, MaintenanceJob, Part, and JobPart.
Database guarantees include primary keys, unique machine serials, foreign keys,
non-null fields, a nonnegative price check, and a composite JobPart primary key.
The unique technician-name constraint is a documented design assumption, not a
rule inferred from the legacy data. A connection event enables
`PRAGMA foreign_keys = ON`; the program printed `foreign_keys=1`.

Application validation gives useful input errors and validates calendar dates
and part-number syntax. Database constraints remain authoritative across all
writers for declared identity, uniqueness, references, and shared numeric
invariants. The current SQLite DDL does not include a part-number-format check,
and SQLite's dynamic type system means `NUMERIC(9,2)` alone is not perfect
domain validation.

Migration must not silently repair the fixture: orphan job 3, duplicate
`P-1003`, `unknown`, and each list token require an exception/owner decision.

## I. Test results

The original 19 October record contains 11 passing tests. After the shared
part-number validator and its focused test were added, 12 tests ran and 12
passed; zero failed on 3 December 2026.

Pydantic tests:

- valid models and structured parts;
- invalid serial number;
- invalid installation date;
- missing required attribute;
- invalid negative price;
- duplicate part in job.
- valid `P-<digits>` job parts accepted and `P-ABC`, `P-`, and `INVALID` rejected.

Database tests:

- duplicate machine serial rejected;
- orphan machine reference rejected;
- duplicate job-part rejected;
- correct m:n rows accepted;
- negative price rejected.

The first development run had six Pydantic import errors and one DDL formatting
exception. These were fixed by avoiding postponed annotations in the
dynamically loaded test module and converting the DDL compiler to text before
normalization. Both the preserved historical run and the current correction
verification are green.

## J. Historical human-participation status and current remainder

The following list recorded the situation when the original technical report
was written. Later commits completed or documented personal study, Reflection
02, the in-pod discussion, and reciprocal peer reviews. Those later artifacts
supersede the corresponding pending items below.

- Genuinely study the concepts and record the date/duration.
- Review every diagram and practice explaining keys and cardinalities.
- Rewrite or confirm the personal reflection in the student's own voice.
- Discuss the work with the Task Pod and another pod.
- Record three to five genuinely agreed lessons and any disagreement.
- Obtain real peer-review/checkpoint feedback.
- Select one diagram with the pod and post it to Discord.
- Add the real discussion, reviewer, and Discord evidence.

The current record supersedes the earlier remainder assessment: Task A now
records two separate 15-minute Task Pod segments, meeting the workbook's
approximate 30-minute guidance as a student-confirmed duration. A later online
neighboring-pod discussion and five agreed learning points are also documented.
Task C remains partial because the notes do not establish a walkthrough of both
complete study logs and all four sketches, and joint selection of the shared
diagram is not independently verified. The authentic Discord publication and
its explanation are now verified and linked from the study log.

## K. Risks and limitations

- The official workbook marks content below its draft boundary as provisional.
- The fixture is tiny; observed counts do not establish business-wide
  cardinality.
- SQLite has no native strict calendar-date type; Pydantic performs the strong
  parse in this implementation.
- A 1:1 child FK plus uniqueness enforces at most one child, not mandatory
  existence of a child for every parent.
- Mermaid CLI was not installed during the original implementation. The
  diagrams were later visually inspected on GitHub and rendered without an
  observed Mermaid error.
- External links can change. The official workbook, SQLite, Mermaid, Pydantic,
  and SQLAlchemy sources were accessed during this work.

## L. Recommended independent-review checks

1. Run the README commands from a fresh clone.
2. Confirm the intentional SQL errors are followed by unchanged counts.
3. Compare every Mermaid edge with the DDL foreign keys and nullability.
4. Check the text-vs-numeric price counterexample.
5. Confirm all `*.db` files are ignored and `main.py` is absent from commits.
6. Confirm `git diff 84f5fcb..HEAD -- module-01` is empty.
7. Render the Mermaid blocks in GitHub and inspect labels visually.

## M. Final status

**Technical implementation and the documented Task A duration are complete;
Task C remains partially complete.**

The neighboring-pod exchange and five agreed points are student-reported rather
than independently observed. This status does not claim the missing complete
study-log/four-sketch walkthrough or joint diagram selection. The Discord
submission itself, including its diagram and technically specific explanation,
is verified. Published reciprocal peer-review comments are separate evidence
and do not establish the remaining Task C elements.
