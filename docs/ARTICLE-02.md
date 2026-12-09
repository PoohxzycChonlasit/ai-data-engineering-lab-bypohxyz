# จาก Pipeline ไปสู่ Production Data Engineering (Advanced reading)
บทความเสริมหลังเส้นทางสอบ ไม่ใช่เนื้อหาข้อสอบที่ยืนยันแล้ว และไม่ใช่ระบบที่ deploy แล้ว

## 1. Bronze, Silver, Gold
Bronze เก็บข้อมูลตามที่รับมา พร้อม source, ingest time และ schema version. Silver แปลง type, normalize, deduplicate, validate และแยก reject. Gold สร้างข้อมูลที่ตรง business definition เช่น customer mart หรือ daily revenue. ไม่จำเป็นต้องมีสาม storage systems แยกกัน; เริ่มจากไฟล์และฟังก์ชันเล็ก ๆ. Parquet เป็น columnar file format ไม่ใช่ transactional table format. Delta Lake เพิ่ม transaction log และ table semantics; อย่าเรียกไฟล์ parquet ธรรมดาว่า Delta table.

Workshop: ใช้ sales.csv เป็น bronze. สร้าง input สอง batches ที่ line_id ซ้ำ 1 รายการ; นิยาม duplicate identity และ conflict policy; silver ต้องมี unique line_id; gold total ต้องตรงกับ valid lines. รันสองรอบและตรวจผลไม่เปลี่ยน. แยก duplicate ที่ payload ตรงจาก conflict ที่ payload ต่าง; ไม่ทิ้งเงียบ. เก็บ metadata จำนวน input/valid/reject/duplicate และ assert reconcile. ฝึกบนข้อมูลจำลองเท่านั้น.

## 2. Incremental, CDC และ idempotency
Full refresh อ่านข้อมูลทั้งหมดทุกครั้ง; incremental อ่านส่วนที่เพิ่มหรือเปลี่ยน. Watermark แบบ max timestamp อย่างเดียวอาจพลาดข้อมูลมาช้าและรายการที่ timestamp เท่ากัน. CDC ส่ง changes จากต้นทางรวม insert/update/delete เมื่อระบบรองรับ. กำหนด key/version/tombstone และ checkpoint ที่เลื่อนหลัง publish สำเร็จ. ถ้า process ล้มหลัง publish แต่ก่อน checkpoint, retry ต้องไม่ทำให้ยอดซ้ำ. การใช้ MERGE ต้องมี unique source key และนิยาม update order. Exactly-once เป็นคุณสมบัติ end-to-end ภายใต้เงื่อนไข ไม่ใช่สัญญาที่ engine ให้เสมอ.

Workshop: จำลอง batch 1 และ batch 2 มี key ซ้ำและ late event; สร้าง replay test และ crash-before/after-commit scenarios. Acceptance: full rebuild และ incremental ได้ output เท่ากันตาม policy; ห้ามข้าม late rows โดยไม่มีเหตุผล.

## 3. Spark performance
Driver วางแผน; executors ประมวลผล partition. Narrow transformation เช่น filter มักไม่ต้อง redistribute; groupBy และ join บางแบบทำ shuffle. อ่าน explain plan และ Spark UI เพื่อหา bottleneck ไม่เดาจากจำนวน CPU. broadcast join เหมาะกับด้านเล็กที่ fit memory; skew ทำให้บาง task หนักกว่าที่เหลือ; caching มีต้นทุนและไม่ควรใช้ทุก DataFrame. AQE ช่วยปรับ physical plan เมื่อมีสถิติ runtime. เปรียบเทียบวิธีบน input เดียวกัน, ตรวจ output equivalence, แยก cold/warm runs, ทำซ้ำ และวัด wall time/peak memory/shuffle เมื่อมีข้อมูล. local mode ไม่ได้พิสูจน์ distributed scalability.

Workshop: สร้าง dataset จำลองเพิ่มทีละขนาดที่เครื่องรับได้, ทำ aggregation ก่อน/หลังปรับ partition และบันทึกผล. ไม่มีผล benchmark สมมติ. หยุดเมื่อใช้ทรัพยากรเกิน budget.

## 4. Orchestration และ observability
DAG คือ dependency graph; scheduler จัดเวลา; task ต้องรายงาน status และเหตุผล failure. แยก transient failure จาก invalid data. retry แบบ bounded; log run_id, dataset version, rows, duration, error class; ห้าม log PII/secrets. Backfill ใช้ partition scope ที่ชัดเจน. ส่งมอบ output แบบ atomic เท่าที่ storage รองรับ. เริ่มด้วย Python CLI และ unit tests; ไม่ต้องลง Airflow/Kafka เพียงเพื่อฝึกแนวคิด.

Workshop: ทำ ingest → validate → aggregate → publish เป็นฟังก์ชันแยก; inject error ก่อน publish และทดสอบ restart. Acceptance: เมื่อ validation fail ไม่ publish gold ใหม่; rerun input เดิมไม่เพิ่มยอด.

## 5. Structured Streaming
Event time คือเวลาที่เหตุการณ์เกิด; processing time คือเวลาที่ระบบเห็น. Window แบ่งช่วงเวลา; watermark ใช้จัดการ late data และ state retention ตาม semantics ของ engine. ต้องเลือก policy สำหรับข้อมูลที่มาช้าเกินขอบเขต. Checkpoint รักษาความต่อเนื่อง แต่ต้องเข้าใจ source/sink guarantees. เริ่มจำลองด้วย list ของ event ในลำดับที่มาถึงสลับกัน แล้วจึงใช้ Spark streaming ด้วย local file source ใน environment ที่อนุมัติ.

Workshop: events เวลา 10:01, 10:03, 10:02 มาถึงตามลำดับดังกล่าว; คำนวณหน้าต่างตาม event time เปรียบเทียบกับ arrival time. เพิ่ม duplicate event_id และ late event; เขียน expected outcomes ก่อน implement.

## 6. Security, governance, data quality
ใช้ least privilege, แยก dev/test/prod, data classification, retention, lineage, schema contract, audit. นิยาม nullability, primary/business key, units, timezone และ currency. ตรวจ completeness, uniqueness, referential integrity, range, freshness. อย่าใช้ข้อมูลลูกค้าจริงหรือข้อมูลบริษัทใน repo การเรียน. Data contract failure ต้องตรวจสอบได้และมี owner. สิ่งนี้เป็นพื้นฐานสำหรับ Unity Catalog และ governance platform แต่ไม่จำเป็นต้องเปิดบัญชี cloud ก่อนสอบ.

อ้างอิง: docs/SOURCES.md; Databricks medallion architecture และ Apache Spark docs ตาม version ที่ใช้. Workshop ในบทนี้ยังเป็นข้อกำหนดฝึก ไม่ใช่ implementation/test ที่เสร็จแล้ว.
