# SQL dialect differences — quick comparison

แกน query `SELECT/FROM/WHERE/JOIN/GROUP BY/HAVING/CASE/COALESCE/EXISTS/CTE/window` ใช้คล้ายกันในระบบสมัยใหม่ แต่ฟังก์ชัน, type, limit, string/date syntax และ version ต่างกัน

| งาน | SQLite | MySQL 8.4 | PostgreSQL | Oracle |
|---|---|---|---|---|
| จำกัดแถว | `LIMIT 10` | `LIMIT 10` | `LIMIT 10` หรือ `FETCH FIRST 10 ROWS ONLY` | `FETCH FIRST 10 ROWS ONLY` |
| full outer join | รองรับรุ่นปัจจุบัน | ไม่มี native `FULL OUTER JOIN`; ใช้ LEFT + unmatched/UNION | `FULL OUTER JOIN` | `FULL OUTER JOIN` |
| set difference | `EXCEPT` | `EXCEPT` (MySQL 8.0.31+); older versions use anti join | `EXCEPT` | `MINUS`; Oracle 23 docs also list `EXCEPT` as a synonym |
| string concat | `||` | `CONCAT(a,b)`; `||` ขึ้นกับ `PIPES_AS_CONCAT` | `||` หรือ `concat` | `||` |
| date + N days | `date(d,'+N day')` | `DATE_ADD(d, INTERVAL N DAY)` | `d + N` | `d + N` |
| date difference | `julianday(b)-julianday(a)` | `DATEDIFF(b,a)` (days) | `b-a` (days) | `b-a` (days) |
| case-insensitive match | `LOWER(x)=LOWER(y)` | collation/`LOWER` | `ILIKE` หรือ `LOWER` | collation/`LOWER` |
| identifier quote | `"name"` หรือ backtick | backtick; `"` ขึ้นกับ mode | `"name"` | `"name"` |
| integer division | ขึ้นกับ operand type | integer division behavior / `DIV` | integer operands truncate | `NUMBER` arithmetic |

Portable habits: ISO dates, explicit aliases, `CASE`, `COALESCE`, `EXISTS`, `LEFT JOIN`, explicit `ORDER BY`; avoid relying on implicit casts, alias use inside WHERE, implicit row order, vendor date formats, and `SELECT *` in joins. Quote text literals with single quotes; identifier quoting is different.

ใน workspace นี้ code-gap bank ใช้ SQLite 3.49.1 เป็นสะพานทดสอบและมี bundled MySQL 8.4.11. Oracle/PostgreSQL ไม่ได้รันจริง; ตารางข้างต้นเป็น syntax reference ไม่ใช่ runtime verification. ตรวจ compatibility กับ version/SQL mode.

อ่านเพิ่มจาก official docs: [MySQL 8.4 set operations](https://dev.mysql.com/doc/refman/8.4/en/set-operations.html), [Oracle 23 set operators](https://docs.oracle.com/en/database/oracle/oracle-database/23/sqlrf/Set-Operators.html), [PostgreSQL date/time operations](https://www.postgresql.org/docs/current/functions-datetime.html), [SQLite 3.39 RIGHT/FULL JOIN release notes](https://www.sqlite.org/releaselog/3_39_0.html).
