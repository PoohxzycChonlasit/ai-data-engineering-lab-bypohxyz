# Timed coding assessment preparation — start here

This guide models a practice format and is not an official assessment, answer key, or guarantee of coverage.

## Practice format assumptions

| Section | Practice format | Time budget | Skills to practice |
|---|---|---:|---|
| SQL | 16 Code Gaps | 80 minutes | JavaScript, Node.js, Oracle, PostgreSQL, SQL |
| Python | 1 programming task | 45 minutes | Data Analysis with Python, Data Science, Python 3.x |
| Total | 17 tasks | 125 minutes | Practice time budget |

The topic list, question weights, allowed libraries, SQL dialect, and exact assessment rules are unknown. Use the current instructions supplied with any real assessment; this guide contains only synthetic practice.

## Workspace setup (Day 0; outside the study-hour budget)

1. Open the [competency map](exam_prep/COMPETENCY-MAP.md) and locate each lesson and checker.
2. Check only the runtimes already available: `py -3.12 --version` and `node --version`. Do not install packages for this route.
3. Open the SQL and Python starters and mock folders in an editor.
4. Begin Day 1 with a worked example and type-along. Use [guided checks](exam_prep/CHALLENGE-FIRST.md) only after studying that topic; hints are allowed.

## Five-day study route (25 net hours; five hours per day)

| Day | Five-hour plan | Practice evidence |
|---|---|---|
| 1 | 30m SQL/Python worked examples and type-along; 1h30 SELECT/filter/order/NULL; 2h joins, grain, GROUP/HAVING; 1h guided practice | Explain LEFT JOIN, NULL and fanout; solve a short variation with hints if needed. |
| 2 | 2h30 CTE/subquery/window/set/date examples; 30m Oracle/PostgreSQL syntax transfer; 2h JavaScript arrays and Node async/database boundaries | Translate a query and handle duplicate/error cases on changed input. |
| 3 | 2h Python functions/collections; 1h grouping/sorting; 1h CSV/invalid data; 45m P05 timed; 15m review | Add scratch cases for invalid-first duplicates, zero amounts and multiple days. |
| 4 | 2h pandas/NumPy; 1h statistics/data science; 1h SQL-to-Python reconciliation; 1h targeted review | Reconcile row counts/totals and explain missing-data choices. |
| 5 | Mock A (125m) plus 125m for Mock B **or** targeted repair, then 50m review | Use Mock A as a timed practice baseline; choose the second block from recurring errors. Do not infer readiness from one score. |

This is a planned study budget, not a measured learning time or evidence that all skills can be mastered in five days. Take short breaks outside the net-hour budget.

## How to use the materials

- Read the Thai explanation and type along; predict the output, run it, then change at least one input.
- Edit a starter before opening `solutions/`; use the checker as written.
- Each practice area has a contract, run/check command, hints, and separate explanations.
- Work independently on timed practice. Use a tutor only when the applicable assessment rules permit it.

## Priority

**Core:** SQL through window functions, Python functions/collections, data contracts and data quality. Practice both SQL and Python under the stated time budgets.

**Also practice:** Oracle/PostgreSQL syntax differences, JavaScript/Node.js transformations, pandas/NumPy, and descriptive statistics. These are learning topics, not guaranteed separate questions.

**Optional:** PySpark, deep optimizer topics, advanced ML/clustering, and production infrastructure.

This kit teaches and checks practice tasks only. Readiness must be assessed from independent performance on new inputs; no score or schedule here is a company cutoff.
