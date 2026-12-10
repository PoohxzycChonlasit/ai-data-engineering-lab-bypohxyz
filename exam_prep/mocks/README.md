# Mock exams

1. `MOCK-A/exam.md` — clinic/visit data.
2. `MOCK-B/exam.md` — library/loan data.

Each contains exactly 16 SQL Code Gaps (80 minutes) and one standalone Python programming task (45 minutes). Total 125 minutes. SQL starters are in each `starters/`; full SQL/Python answers and explanations are separate. Use `schema.sql` as the public sample. Python checks take a candidate file path. The SQL grader compares results against the public sample, a contract-derived semantic stress fixture, and an empty-fact fixture. It also enables SQLite's `reverse_unordered_selects` diagnostic and reverses the MOCK-A visit-line index direction to expose missing secondary sort keys. Tasks whose contract specifies deterministic ordering require an outer `ORDER BY` and specified tie keys; common equivalent key expressions, aliases, and ordinals are checked against the fixtures. This finite reference grader is not a universal SQL-equivalence proof.

Unofficial practice scoring assumption per mock: 48 SQL + 52 Python = 100. This is not assessment scoring or a company cutoff. Never use actual assessment content in these mocks.
