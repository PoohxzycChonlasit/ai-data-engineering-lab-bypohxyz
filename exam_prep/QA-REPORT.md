# Curriculum QA Summary

**Verdict: PASS for the offline synthetic practice kit.** This verifies curriculum and test behavior only; it does not establish individual readiness or predict a live assessment.

## Scope and corrections

The review covered 48 SQL practice tasks and explanations, two 16-question synthetic SQL mocks and their Python tasks, Python P01–P05, JavaScript/Node.js exercises, references, and the learner entry path. No real assessment questions or private datasets were used.

| Area | Corrected issue | Current evidence |
|---|---|---|
| SQL learner data | The bank generator could overwrite starter answers. | Existing starters are preserved; generator behavior was checked with an isolated sentinel. |
| SQL grading | The grader had seven known false positives, under-tested semantic boundaries, and an ORDER BY token-count restriction. | Three stored data states, reverse-unordered and alternate-index-order diagnostics, 43 result-distinguished mutations plus eight deterministic-order contract mutations across all 32 questions (including all seven known cases), and 32 valid alternatives pass through the public grader. Ordered contracts require an outer ORDER BY and specified tie keys; equivalent expressions are checked by fixture behavior rather than exact spelling. |
| SQL correctness | E20 ordered grouped output by an ungrouped value; Mock A Q01 prompt and key disagreed on output columns. | E20 orders by the grouped key; Q01 prompt, starter, reference and stored result use `(visit_id, line_total)`. |
| JavaScript | Null, blank and boolean amounts could coerce to zero and reserve a duplicate key. | Contract rejects invalid types before deduplication; zero remains valid and invalid-first duplicates are tested. |
| Python | Integer fields could truncate fractions or raise on infinity; float conversion could overflow. | Whole-number fields accept exact integers/integer-form strings; amount fields validate finite float range. Boundary tests cover overflow, booleans, fractions, NaN/Infinity and invalid-first duplicates. |
| Teaching path | Some tasks preceded worked examples and references had an undefined pandas input. | Guided checks follow examples; the pandas example defines its inputs and expected A/B/C output. |

## Competency coverage

| Skill area | Practice included | Verification limit |
|---|---|---|
| SQL | 48 graduated Code Gaps, explanations, hints and two 16-question mocks | SQLite bridge only; finite synthetic cases are not a universal equivalence proof. |
| Oracle | Dialect reference and translation exercises | Documentation-reviewed; no native Oracle runtime. |
| PostgreSQL | Dialect reference and translation exercises | Documentation-reviewed; no native PostgreSQL runtime. |
| JavaScript | Array/object validation, deduplication and grouping | Node tests pass. |
| Node.js | Async boundary, parameterized query and error propagation | Stub tests pass; no real driver was used. |
| Python 3.x | P01–P05 and both mock programming tasks | Practice and mock suites pass. |
| Data Analysis with Python | Cleaning, reconciliation, pandas group/merge and standard-library alternatives | pandas example runs; assessment package permissions are unknown. |
| Data Science | Descriptive statistics, missingness and interpretation | NumPy/statistics examples run; no causal or readiness claim. |

## Verification

- `py -3.12 -B exam_prep/sql/verify.py` — PASS.
- `py -3.12 -B exam_prep/mocks/verify.py` — PASS.
- `py -3.12 -B exam_prep/python/check.py exam_prep/python/solutions.py` — PASS.
- Mock A and Mock B Python checks using their `python_solution.py` — PASS.
- `node --check exam_prep/js/solutions.mjs` and `node exam_prep/js/test.mjs exam_prep/js/solutions.mjs` — PASS.
- Existing regression references L01–L05, A01–A02, D01, M01 and M02 — PASS.
- Focused mock suite: 43 result-distinguished non-equivalent SQL mutants and eight deterministic-order contract mutants rejected, including the seven reported false positives; all 32 questions have at least one contract-derived mutation. Thirty-two valid alternative answers pass. Independent alternatives generated 96 snapshot outputs across three data states and both mocks; every output cross-checked against the reference keys. Alternate index direction exposes MOCK-A Q01's secondary sort; fixture-evaluated tie checks reject MOCK-A and MOCK-B Q14 queries that omit or neutralize the required outer tie key while accepting aliases, CTE projections, ordinals, and equivalent expressions.
- The mock verifier checks public sample, semantic stress, and empty-fact fixtures, plus SQLite's `reverse_unordered_selects` diagnostic. This finite suite is not an exhaustive SQL-equivalence proof.
- Earlier independent expected-output derivation matched 160/160 outputs across two primary synthetic fixture states; its temporary derivation script is historical evidence.
- The pandas, NumPy, statistics, and type-along examples produced their documented outputs.

UTF-8 validation passed for all 465 publication files, and local Markdown links passed across all 180 Markdown files. No credential-pattern or non-example email-domain hits were found in the publication set.

## Practice format and schedule assumptions

The practice route models 16 SQL gaps in 80 minutes and one Python task in 45 minutes. The five-minute SQL average follows from division; completion times are not measured. The study plan allocates 25 net hours over five relative study days. This is a planning estimate, not a mastery or company scoring threshold. Mock A is the timed baseline; the next block can be Mock B or targeted repair.

The mocks and examples are synthetic. Exact topics, scoring, allowed packages and dialect remain unknown. No PySpark section is modeled as required.

## Sources and limitations

Oracle, PostgreSQL, pandas and Python documentation was used to check syntax and statistical claims. Native MySQL execution was blocked before the server ran; no retry was made. Native Oracle and PostgreSQL were not exercised. Package availability does not establish what a real assessment permits.

See [VERIFICATION.md](VERIFICATION.md) for the command summary and [QA-MANIFEST.sha256](QA-MANIFEST.sha256) for SHA-256 hashes of the exact published Git blob bytes; verify against repository blobs because Windows checkout settings may change line endings (the manifest excludes itself).
