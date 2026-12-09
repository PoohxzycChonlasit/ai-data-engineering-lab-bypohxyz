# Verification Ledger — AIDE-LEARNING-004 (`2026-12-09`)

## 1. Native Runtime Verification (VERIFIED)
- **Python**: `3.12.10` (`py -3.12` + `.venv\Scripts\python.exe`)
- **Java JDK (Portable)**: `OpenJDK 17.0.21.1+2` (Eclipse Temurin LTS) — session-local `JAVA_HOME`
- **PySpark (Project-local `.venv`)**: `pyspark 3.5.5` (`py4j 0.10.9.7`, `numpy 2.5.5`, `setuptools 84.2.1`)
- **MySQL Community Server (Portable)**: `8.4.11` LTS (`Win64 x86_64`), bound exclusively to `127.0.0.1:3306`, restricted account `'lab_user'@'127.0.0.1'` on `lab_training`
  - `SELECT VERSION();` → `8.4.11`
  - `mysql/setup.sql` → **PASS** (`SETUP_OK`)
  - `mysql/practice.sql` → **PASS** (`PRACTICE_OK` — `SELECT/WHERE`, `LEFT JOIN + COALESCE`, RFM with `DATEDIFF` + `COUNT(DISTINCT invoice)`, `CTE + ROW_NUMBER()`)
  - Shutdown: `mysqladmin shutdown` → **MYSQL_STOPPED_CLEANLY**

## 2. Full 23/23 Automated Regression Matrix

| กลุ่ม | Targets | `--reference` | Blank Starter | หมายเหตุ |
|---|---|---|---|---|
| **Core (SQL/Python/ETL/Capstone)** | `L01`–`L05`, `L10` | **PASS (6/6)** | **FAIL (6/6)** | L01–L02 ใช้ SQLite `:memory:` bridge; MySQL จริงยืนยันแยกผ่าน `mysql/*.sql` |
| **Core (Native PySpark 3.5.5 + JDK 17)** | `L06`–`L09` | **PASS (4/4)** | **FAIL (4/4)** | รันบน SparkSession `local[2]` จริง; ซ่อม `L09/test.py` ให้ใช้ `s.sql(...)` เพื่อหลีกเลี่ยง Python worker `EOFException` บน Windows |
| **Advanced (A01–A10)** | `A01`–`A10` | **PASS (10/10)** | **FAIL (10/10)** | รัน offline ด้วย Python 3.12 stdlib / SQLite (ไม่เรียก cloud/paid API) |
| **Assessments** | `D01`, `M01`, `M02` | **PASS (3/3)** | **FAIL (3/3)** | Diagnostic 30m + Mock Exam Variant A & B (210m) |
| **รวมทั้งหมด** | **23/23 Units** | **PASS (23/23)** | **FAIL (23/23)** | **Zero errors; zero leaked solutions** |

## 3. Independent Review Evidence
- **AIDE-LEARNING-003 Final Review**: **PASS** (0 blocking findings; AST-verified 23/23 starter `exercise.py` raise `NotImplementedError`; `progress.md` preserved as `NOT_STARTED`).
- **AIDE-LEARNING-004 Runtime & Repair Review**: ตรวจซ้ำ `.gitignore`, `docs/ENVIRONMENT.md`, `levels/L09/test.py`, และ `docs/VERIFICATION.md`
