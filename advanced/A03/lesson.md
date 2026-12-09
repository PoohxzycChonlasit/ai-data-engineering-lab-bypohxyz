# A03 — Advanced Python Engineering: Generators, Dataclasses & Retry

> **ขอบเขต**: Supplementary / Advanced Software Engineering for Data Pipelines

## 1. What & Why
- **Generator (`yield`)**: ประมวลผลไฟล์ขนาดใหญ่ทีละแถวด้วยหน่วยความจำ $O(1)$ แทนการโหลดทั้งไฟล์เข้า RAM
- **Dataclass**: กำหนด Data Contract ที่ชัดเจนพร้อม Type Hints
- **Retry Helper**: รองรับ transient failure (เช่น network blip) โดยจำกัดจำนวนครั้งสูงสุด

## 2. Exercise (`stream_high_value`, `retry_call`)
เปิด `advanced/A03/exercise.py`:
1. `stream_high_value(rows, min_amount)`: เป็น Generator (`yield`) คืนแถวที่ `quantity * price >= min_amount`
2. `retry_call(fn, max_attempts=3)`: เรียก `fn()` สูงสุด `max_attempts` ครั้ง หากเกิด `Exception` ให้ลองใหม่จนครบจำนวนแล้วค่อย raise exception สุดท้าย

## 3. Check
- `py -3.12 -B advanced/A03/example.py`
- `py -3.12 -B check.py A03`
