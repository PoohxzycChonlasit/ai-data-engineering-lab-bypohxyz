# Practice format assumptions and curriculum mapping

This offline kit uses the following format as a study assumption. It does not reproduce live assessment questions or rules.

| Practice section | Format | Time budget | Skills covered in this kit |
|---|---|---:|---|
| SQL | 16 Code Gaps | 80 minutes | JavaScript, Node.js, Oracle, PostgreSQL, SQL |
| Python | 1 programming task | 45 minutes | Data Analysis with Python, Data Science, Python 3.x |
| Total | 17 tasks | 125 minutes | Practice budget only |

Average SQL time is five minutes per item by arithmetic; this is not measured learner time. Scoring, allowed libraries, SQL dialect, question topics and rubric are unknown. The materials use synthetic examples and make no readiness or coverage guarantee.

## Curriculum mapping

| Existing area | Relevant foundation | Practice extension |
|---|---|---|
| L01 / A01 SQL | Filters, joins, aggregation, NULL, CTEs and windows | Short Code Gap tasks, dialect notes and grader |
| L02 SQL | Customer summaries, joins, grouping and windows | Grain, fanout and debugging practice |
| L03 / A02 Python | Variables, loops, dictionaries, functions, typing and tests | Data-processing contracts and timed practice |
| L04 | CSV, types, exceptions, duplicates and invalid rows | Explicit missing/invalid/duplicate behavior |
| L05 | ETL/data contracts | Focused transform and reconciliation exercises |
| L06–L09 | PySpark, RFM and ML | Optional extension; native Spark runtime is not part of the verified practice setup |
| M01/M02 | Longer synthetic mocks | Supplementary practice; the current route uses two shorter SQL/Python mocks |

## Runtime note

Use only runtimes and packages already available and permitted by the applicable assessment. SQLite is a local SQL bridge; Oracle, PostgreSQL and MySQL examples are not native-runtime verified. Package availability does not imply assessment permission. Current technical results are summarized in [VERIFICATION.md](VERIFICATION.md) and [QA-REPORT.md](QA-REPORT.md).
