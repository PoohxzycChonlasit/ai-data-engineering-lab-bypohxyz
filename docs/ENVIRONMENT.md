# สภาพแวดล้อมและความเข้ากันได้ (Environment Readiness Report)

อัปเดตล่าสุด: `2026-12-09` (ตรวจจริงบนเครื่องเป้าหมาย ไม่มีการติดตั้งหรือแก้ค่า global)

## 1. สรุปสถานะเครื่องปัจจุบัน (VERIFIED)

| รายการ | สถานะ | รายละเอียดที่ตรวจพบ | หมายเหตุการใช้งาน |
|---|---|---|---|
| **Python** | VERIFIED (พร้อมใช้) | `Python 3.12.10` (`py -3.12` และ `python`) | ใช้รัน L01–L05 และ L10 ได้ทันที |
| **Python Packages** | VERIFIED (พร้อมใช้) | `sqlite3` (builtin), `numpy 2.5.1`, `pandas 3.0.6`, `scikit-learn 1.9.0`, `pytest 9.1.1` | เพียงพอสำหรับ SQLite bridge, Python, Data Quality และ Offline ML |
| **VS Code** | VERIFIED (พร้อมใช้) | `1.149.0` (x64) | พร้อมใช้เปิดโฟลเดอร์และรัน Terminal |
| **Git** | VERIFIED (พร้อมใช้) | `git version 2.55.0.windows.2` | โฟลเดอร์นี้ยังไม่ได้ init git repo (ไม่มี `.git`) |
| **Disk Space** | VERIFIED (เพียงพอ) | Drive `F:` ว่าง `128.49 GB` / Drive `C:` ว่าง `80.60 GB` | เพียงพอสำหรับชุดฝึกและข้อมูลสังเคราะห์ |
| **MySQL CLI / Server** | BLOCKED (ไม่พบใน PATH) | `mysql` command not found | ใช้ SQLite ในหน่วยความจำสำหรับ L01–L02 ไปก่อน (ไม่ใช่ MySQL จริง) |
| **Java (JDK)** | BLOCKED (ไม่พบใน PATH) | `java` command not found | จำเป็นก่อนรัน PySpark (L06–L09) |
| **PySpark** | BLOCKED (ยังไม่ได้ติดตั้ง) | `ModuleNotFoundError: No module named 'pyspark'` | พักการรัน L06–L09 ไว้จนกว่าจะได้รับอนุมัติให้ติดตั้ง JDK + PySpark |

## 2. ข้อแตกต่างสำคัญ: SQLite Bridge vs MySQL จริง
- **L01–L02** ใช้ `sqlite3` ในหน่วยความจำ (`:memory:`) เพื่อฝึก **Standard SQL logic** (`SELECT`, `WHERE`, `ORDER BY`, `JOIN`, `GROUP BY`, `HAVING`, `CTE`, `WINDOW`) ให้รันตรวจอัตโนมัติได้ทันทีโดยไม่ต้องเปิดฐานข้อมูล
- **SQLite ไม่ใช่ MySQL**: ห้ามถือว่าการผ่าน SQLite เป็นการยืนยันความเข้ากันได้กับ MySQL 100% เพราะต่างกันในเรื่อง:
  - Data types & strictness (`SQLite` dynamic typing vs `MySQL` strict SQL mode)
  - Date/Time functions (`DATEDIFF()` ใน MySQL vs `julianday()` ใน SQLite)
  - `NULL` ordering, `GROUP BY` (`ONLY_FULL_GROUP_BY`), และ transaction semantics
- สคริปต์สำหรับ MySQL 8.x แยกไว้ที่ `mysql/setup.sql` และ `mysql/practice.sql` ให้รันเฉพาะบน training schema ที่เจ้าของอนุญาตเท่านั้น (ตรวจ `SELECT VERSION();` ก่อนเสมอ ห้ามรันกับ production)

## 3. แนวทางก่อนเข้าสู่ PySpark (L06–L09)
- ก่อนรัน L06–L09 ต้องตรวจสอบ `py -3.12 --version`, `java -version`, และ `py -3.12 -c "import pyspark; print(pyspark.__version__)"`
- **ห้ามติดตั้งเองโดยไม่ได้รับอนุญาต** และห้ามแก้ `JAVA_HOME` หรือ global environment โดยไม่ตรวจ compatibility matrix ของ Spark release ที่เลือก
- เมื่อพร้อมใช้งาน ให้รันเฉพาะ `local[2]`, `spark.sql.shuffle.partitions=2`, และ dataset ขนาดเล็ก (ไม่เปิด cloud cluster)
- เอกสารอ้างอิงอย่างเป็นทางการ:
  - [PySpark Installation](https://spark.apache.org/docs/latest/api/python/getting_started/install.html)
  - [PySpark Quickstart DataFrame](https://spark.apache.org/docs/latest/api/python/getting_started/quickstart_df.html)
