# Guided practice after worked examples

Learners refreshing foundational concepts should first read the explanation and follow a worked example/type-along. Use the short checks below afterward; hints are allowed, and if a step is difficult, review the example before trying changed input. Use synthetic practice content; these checks are not a cold test or a readiness score.

| Competency | Guided check after the example (file/command) | Evidence to look for |
|---|---|---|
| SQL | Try E10/E37: [SQL bank](sql/LESSON.md), edit the starter | Explain NULL, grain and fanout; handle a changed input. |
| Oracle/PostgreSQL | Do the [offline translation exercises](reference/DIALECT-PRACTICE.md) after the dialect guide | Identify syntax and version boundaries. |
| JavaScript/Node.js | Edit `js/starter.mjs`; run the Node checker | Group rows correctly and propagate async errors. |
| Python 3.x | Try P03 in `python/starter.py`; run the checker | Meet the signature/return contract and handle edge cases. |
| Data Analysis with Python | Use toy rows to compare standard-library and pandas totals | Reconcile totals and row counts under the stated policy. |
| Data Science | Compare mean and median of `[2, 3, 3, 100]` | Explain why the median is 3 and how the outlier affects the mean. |

## Choose review from the gap

- SQL semantics or row counts after a join → revisit the join/NULL/grain worked example, then try E10/E37/E39 with hints.
- Query structure or ordering → try E01/E08/E26/E29; review logical order and window functions.
- Dialect translation → read only the relevant row in the comparison table and check version caveats.
- JavaScript transformation → repeat the type-along with a duplicate or missing-value row.
- Python contracts or types → try P01/P02, then P05 when ready.
- pandas/statistics → review the relevant reference section; also practice a standard-library version.

## Mastery evidence

Passing a guided check is not mastery evidence. Use a new self-created input without hints, pass the checker, and explain a counterexample to one common incorrect approach. Public checkers use visible fixed cases and do not prove unseen transfer; running a reference solution is not evidence of learner ability.
