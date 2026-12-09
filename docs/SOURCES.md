# แหล่งอ้างอิงและขอบเขตหลักสูตร (Sources, Versions & Curriculum Coverage Map)

## 1. แหล่งอ้างอิงหลักและข้อจำกัด (Sources, Versions & Licensing)

| แหล่งข้อมูล | เวอร์ชัน / ขอบเขต | สิทธิ์การใช้งาน & ข้อจำกัด |
|---|---|---|
| **Python Quant Lab** (`pypxthon-learning-basic`) | Commit `e6ba55f106005901e4c225de9b7a06615ee272a5` | **Read-only**; นำเฉพาะรูปแบบการออกแบบบทเรียน (lesson/example/exercise/hints/solution/test) มาประยุกต์ ไม่คัดลอก source code และไม่แก้ไข repo ต้นทาง |
| **Gosoft E-Learning PDF** (`Py_Spark_e_learning_a14168f8d6.pdf`, pp. 1–15) | SparkSession, CSV, EDA, aggregate, timestamp, Window, joins, RFM, VectorAssembler, StandardScaler, KMeans, elbow, cluster interpretation | **ไม่แจกจ่ายซ้ำ (Not redistributed)**; ใช้เป็นแนวทางหัวข้อหลักเท่านั้น ไม่ใช่ข้อสอบจริง |
| **Python Official Docs** | Python 3.12 (`https://docs.python.org/3/tutorial/`) | PSF License; ใช้เป็นมาตรฐาน syntax และ `sqlite3` / `csv` stdlib |
| **MySQL 8.4 Reference Manual** | `SELECT`, `Aggregate Functions`, `Window Functions` (`https://dev.mysql.com/doc/refman/8.4/en/`) | Oracle Docs; ใช้เป็นมาตรฐาน SQL dialect สำหรับงานจริงและ MySQL scripts |
| **Apache Spark / PySpark Docs** | Latest / Match installed release (`https://spark.apache.org/docs/latest/api/python/`) | Apache-2.0; ต้องตรวจ version compatibility กับ Python 3.12 และ JDK ก่อนใช้งาน |
| **Databricks Medallion Architecture** | `https://docs.databricks.com/aws/en/lakehouse/medallion` | แนวคิด Bronze / Silver / Gold สำหรับ L05 และ A03/A05 |
| **NumPy / Pandas / scikit-learn** | ตรวจพบในเครื่อง: `numpy 2.5.1`, `pandas 3.0.6`, `scikit-learn 1.9.0` | BSD Licenses; ใช้เสริมการทำความเข้าใจ data processing & ML แบบ offline |
| **Learning Science Evidence** | Worked examples & scaffolding (`doi:10.1177/07356331231174454`), Spaced/interleaved retrieval (`doi:10.1145/3291279.3339411`) | สนับสนุนโครงสร้าง 7 ขั้นตอนและ spaced review (ไม่ได้รับประกันผลสอบรายบุคคล) |

## 2. ข้อผิดพลาด/จุดล้าสมัยที่ตรวจพบในเอกสารต้นทาง (Known Tutorial Bugs)
จากการตรวจสอบ `Py_Spark_e_learning_a14168f8d6.pdf` พบจุดที่ต้องแก้ไขเมื่อสอนและทำโจทย์จริง:
1. **RFM Aggregation Bug**: การกรองเอาเฉพาะแถวล่าสุด (latest-row filtering) ก่อนคำนวณ Frequency และ Monetary ทำให้ค่า F และ M ผิดพลาด — การคำนวณ RFM ที่ถูกต้องต้อง aggregate จาก **full-history** ของลูกค้าแต่ละราย
2. **Frequency Definition Bug**: การนับจำนวนแถวสินค้า (`COUNT(*)`) แทนการนับจำนวนบิลที่ไม่ซ้ำ (`COUNT(DISTINCT invoice)`) ทำให้ลูกค้าที่ซื้อหลายรายการใน 1 บิลมีค่า Frequency สูงเกินจริง
3. **Elbow Cost Slice Mismatch**: การ slice ค่า cost ไม่ตรงกับช่วง `k` ในลูป K-Means
4. **Recency Convention**: ในแล็บนี้กำหนด Recency = จำนวนวันก่อนวันอ้างอิง (`as_of_date - MAX(day)`) โดยค่าน้อย = ซื้อล่าสุด (ต่างจากบางตัวอย่างใน PDF; ระบุชัดเจนว่าเป็น conventional definition ไม่ใช่เฉลยข้อสอบทางการ)

## 3. แยกขอบเขตสอบ Gosoft vs หัวข้อเสริม (Exam Scope vs Supplementary)

| กลุ่มหัวข้อ | ระดับความสำคัญ | บทเรียนใน Lab | สถานะ |
|---|---|---|---|
| **Official / Core Exam Scope** | **สูงมาก (ทำก่อน 21 ธ.ค. 2026)** | L01–L02 (SQL/MySQL), L03–L04 (Python & Data Quality), L05 (ETL/ELT), L06–L09 (PySpark, Window, RFM, StandardScaler, K-Means), L10 (End-to-End Pipeline) | L01 อัปเกรดสมบูรณ์พร้อมเรียน; L02–L05, L10 มี starter พร้อมตรวจ; L06–L09 รอ PySpark runtime |
| **Supplementary / Advanced Roadmap** | **หลังสอบ (ไม่กีดขวางเส้นทางหลัก)** | A01 (SQL Optimization/EXPLAIN), A02 (Advanced Python), A03 (Data Modeling/Parquet/CDC), A04 (Spark Internals/Skew/AQE), A05 (Delta Lake), A06 (Orchestration), A07 (Streaming), A08 (ML Engineering), A09 (RAG & Retrieval Eval), A10 (Production Platform) | ออกแบบโครงสร้างไว้ใน `docs/CURRICULUM.md` (ยังไม่สร้างไฟล์เพื่อไม่ให้ชะลอการเรียน) |
