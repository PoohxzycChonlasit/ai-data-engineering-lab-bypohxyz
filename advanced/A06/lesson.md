# A06 — Lakehouse Concepts: MERGE (Upsert) & Time-Travel Snapshots

> **หมายเหตุ**: บทนี้เป็นการจำลองแนวคิด ACID MERGE และ Time-Travel แบบ in-memory ด้วย Python เพื่อเข้าใจกลไกภายใน ไม่ใช่ Delta Lake / Apache Iceberg runtime จริง

## 1. What & Why
- **ACID MERGE (Upsert)**: อัปเดตแถวที่มีอยู่แล้วและเพิ่มแถวใหม่ในคำสั่งเดียวอย่าง Atomic
- **Time-Travel (Snapshot Isolation)**: ทุกครั้งที่ commit จะสร้าง version ใหม่ (v0, v1, v2) ทำให้ย้อนดูข้อมูลในอดีตได้โดยไม่แก้ไฟล์เดิม (Immutable Log)

## 2. Exercise (`VersionedTable`)
เปิด `advanced/A06/exercise.py`:
- สร้างคลาส `VersionedTable` ที่มีเมธอด:
  - `merge(updates: dict)`: สร้าง snapshot ใหม่โดยรวมของเดิมกับ `updates` แล้วคืนหมายเลข version ใหม่ (`int`)
  - `read(version=None)`: อ่าน dict ของ version ที่ระบุ (หาก `None` คืน version ล่าสุด)

## 3. Check
- `py -3.12 -B advanced/A06/example.py`
- `py -3.12 -B check.py A06`
