# Curriculum — 10 บทแรก + Advanced Path

## ก่อนสอบ (แผนเป้าหมาย 9–20 ธ.ค. 2026; ปรับตามวันที่เริ่มจริง)
หากเริ่ม 10 ธ.ค. มี 11 วันถึง 20 ธ.ค. = 88 ชั่วโมงสุทธิ. 10–11 SQL 16h; 12–13 Python 16h; 14 data quality/pipeline 8h; 15–17 PySpark/RFM/ML 24h; 18–20 mock/review 24h. หากเริ่มวันที่ 9 ได้อีก 8h ใช้ diagnostic + อุดช่องโหว่. 21 ธ.ค. สอบจริงหากพร้อม; 22–23 สำรอง. เกณฑ์เป้าหมาย mock 90% สองชุดและรายวิชา 85% (ไม่ใช่คะแนนผ่านบริษัท). แบบทดสอบจริง 210 นาที ทำได้ครั้งเดียว ไม่ย้อนแก้คำตอบตามอีเมล. ตรวจอีเมล DevSkiller ก่อนเริ่ม. ไม่ใช้ AI ระหว่างข้อสอบจริงหากไม่ได้รับอนุญาต.

| Level | เนื้อหา | Deliverable | บทที่มีในชุดนี้ |
|---|---|---|---|
| L01 | SQL SELECT, WHERE, ORDER BY, row grain | query ผลตรง | SQL filtering |
| L02 | JOIN, GROUP BY, HAVING, NULL, COUNT, CTE, window | summary ตามลูกค้า | JOIN/aggregate; หัวข้ออื่นมีใน roadmap/คู่มือ |
| L03 | Python variables, loop, dict, functions, input/output | รวมยอดขาย | function exercise |
| L04 | CSV, types, exceptions, duplicate, invalid rows | clean + rejects | cleaning |
| L05 | ETL/ELT, data contracts, idempotency, validation | summary reproducible | pure deterministic batch |
| L06 | SparkSession, schema, DataFrame, filter/select, lazy action | filtered DataFrame | Spark filter |
| L07 | groupBy, join, window, timestamps, rank, row_number | latest transaction | window |
| L08 | RFM, timestamp, distinct invoices, full-history aggregation | one row/customer | Spark RFM |
| L09 | VectorAssembler, StandardScaler, K-Means, WSSSE, silhouette | clustering output | Spark ML |
| L10 | end-to-end data mart + invariants | offline capstone | Python reference |

## ขยายหลังสอบ: ไม่กีดขวางเส้นทางหลัก
A01 SQL intermediate: CTE, correlated subquery, window frames, indexing, EXPLAIN, isolation, transactions, dimensional modeling; lab sales fact/order dimension; ตรวจ totals และ no join fanout. A02 Python advanced: typing, dataclass, generators, context manager, unit/integration tests, profiling, CLI, logging, retry. A03 data modeling/storage: CSV/JSON/Parquet, schema evolution, partitioning, incremental loads, watermark/backfill, CDC concept; lab bronze/silver/gold with deterministic input and replay. A04 Spark advanced: DAG, shuffle, broadcast join, skew, explain, caching, AQE, partition sizes; เปรียบเทียบผลและเวลา baseline ภายใต้ input เดียวกัน. A05 lakehouse: Delta Lake ACID, MERGE, time travel, schema evolution, Unity Catalog concepts; optional separate environment, never claim local parquet is Delta. A06 orchestration: dependency graph, retries, scheduling, checkpoint, atomic publish, observability and alerting; simulate locally first. A07 streaming: event time vs processing time, late events, watermark, deduplication, checkpoint/replay; small local stream only. A08 ML engineering: leakage, time-aware validation, reproducible seed, feature scaling, classification vs clustering, evaluation/monitoring, drift; RFM does not prove churn causally. A09 AI data: data for RAG, chunking, metadata, embeddings, vector search, retrieval evaluation, data rights; local toy corpus; no paid model calls. A10 production capstone: ingest → validate → stage → model → serve/report, recovery, CI, documentation, governance, secrets and cost; synthetic data, no deploy without authority.

สำหรับแต่ละ A-level สร้าง 3–6 บท: article → type along → modify → TODO → independent → debugging → test/transfer. จำนวนเป็นข้อเสนอ ไม่ใช่ไฟล์ที่สร้างแล้ว. ใช้ตัวอย่างต่างชุดกับโจทย์จริง. สร้าง gold output ด้วยการคำนวณอิสระและ edge cases; ห้าม hardcode answer เพื่อผ่าน tests. ไม่ต้องสร้าง 150 ข้อก่อนเริ่มเรียน. เพิ่มบทตามหลักฐานจุดอ่อน.

## Assessment design
Practice: ทำนายผล, เขียนโค้ด, debug, อธิบาย trade-off. Mock: 210 นาที/3 sections; จัดเวลาเริ่มต้น 65/70/75 นาที (สมมติ ไม่ใช่เวลาแยกของบริษัท). สร้างชุด A/B ที่ input ต่างกัน; ไม่เปิด hints/solution. 90% รวม, ≥85% แต่ละวิชาเป็นเป้าหมายภายใน. ห้ามอ้างว่าแบบฝึกคือข้อสอบจริง. สร้าง mock จากเนื้อหาที่ตรวจพบและ syllabus ที่ยืนยันได้.
