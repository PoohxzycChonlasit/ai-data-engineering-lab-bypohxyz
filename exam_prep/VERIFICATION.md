# Verification Record — Public Technical Summary

This record summarizes checks for the synthetic curriculum. It contains no individual learner history or assessment timetable. See [QA-REPORT.md](QA-REPORT.md) for scope and detailed findings.

## Passing checks

- `py -3.12 -B exam_prep/sql/verify.py` — 48 SQL references, counterexample ordering, formatting/comment and tie checks passed.
- `py -3.12 -B exam_prep/mocks/verify.py` — both mock contracts, output columns, scoring, parser behavior and ineffective-order regression passed.
- `py -3.12 -B exam_prep/python/check.py exam_prep/python/solutions.py` — Python practice checks passed.
- Mock A and Mock B Python checks using their `python_solution.py` — passed.
- `node --check exam_prep/js/solutions.mjs` and `node exam_prep/js/test.mjs exam_prep/js/solutions.mjs` — passed.
- Existing reference checks L01–L05, A01–A02, D01, M01 and M02 — passed.
- pandas, NumPy, statistics and type-along examples — executed with documented outputs.
- Independent expected rows matched 160/160 SQL outputs on two primary synthetic fixture states. Finite fixtures do not prove universal SQL equivalence.

## Runtime limits

SQL checks use SQLite as a local bridge. Native MySQL, Oracle and PostgreSQL behavior is not verified. MySQL server startup was blocked by local execution policy; no retry was made. Oracle/PostgreSQL examples are documentation-reviewed only. Package availability does not imply assessment permission.

All assessment-style prompts and datasets in this kit are synthetic practice. The practice schedule is relative Day 1–5 guidance and is not evidence of individual readiness.
