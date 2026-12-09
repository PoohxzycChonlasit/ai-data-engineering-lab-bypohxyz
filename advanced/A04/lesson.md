# A04 — Data Modeling, Medallion Architecture & Incremental CDC

> **ขอบเขต**: Supplementary / Advanced Data Architecture

## 1. What & Why
- **Medallion Architecture**: Bronze (Raw Append-Only) → Silver (Cleaned & Deduplicated) → Gold (Business Aggregates / Data Marts)
- **Incremental Load & Watermark**: โหลดเฉพาะข้อมูลที่ `updated_at > last_watermark` แทนการโหลดใหม่ทั้งหมด (Full Refresh)
- **CDC (Change Data Capture)**: ประมวลผลเหตุการณ์ `INSERT`, `UPDATE`, `DELETE` เพื่อสร้างสถานะล่าสุดของตาราง

## 2. Exercise (`apply_cdc`)
เปิด `advanced/A04/exercise.py`:
- `apply_cdc(events)`: รับ list ของ dict `{"op": "I"|"U"|"D", "id": ..., "value": ...}` ตามลำดับเวลา คืน dict ของสถานะล่าสุด `{id: value}`

## 3. Check
- `py -3.12 -B advanced/A04/example.py`
- `py -3.12 -B check.py A04`
