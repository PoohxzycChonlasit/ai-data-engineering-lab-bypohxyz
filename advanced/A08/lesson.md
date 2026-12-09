# A08 — Streaming Data Engineering: Event Time, Watermark & Late Events

> **ขอบเขต**: Supplementary / Real-Time Streaming Concepts (Offline Simulation)

## 1. What & Why
- **Event Time vs Processing Time**: เวลาที่เหตุการณ์เกิดจริงบนอุปกรณ์ผู้ใช้ vs เวลาที่ระบบได้รับข้อมูล
- **Watermark**: ขีดจำกัดเวลา (`max_event_time - allowed_lateness`) หากมีเหตุการณ์มาช้ากว่า Watermark (`event_time < watermark`) ระบบจะถือว่าเป็น **Late Event** และตัดทิ้ง (หรือส่งเข้า side-output)
- **Deduplication**: ระบบ streaming แบบ At-Least-Once อาจส่ง `event_id` ซ้ำ จึงต้องกรองซ้ำ

## 2. Exercise (`process_stream`)
เปิด `advanced/A08/exercise.py`:
- `process_stream(events, allowed_lateness)`: รับ list ของ `{"id": ..., "event_time": int, "value": int}` ประมวลผลทีละเหตุการณ์:
  - อัปเดต `max_ts = max(max_ts, event_time)` และ `watermark = max_ts - allowed_lateness`
  - ตัดทิ้งหาก `id` ซ้ำ หรือ `event_time < watermark`
  - คืน `(accepted_ids, dropped_late_ids)`

## 3. Check
- `py -3.12 -B advanced/A08/example.py`
- `py -3.12 -B check.py A08`
