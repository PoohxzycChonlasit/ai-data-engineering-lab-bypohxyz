# L10 — Offline capstone: customer data mart

## A · Understand
โจทย์จริงต้องระบุ grain, cutoff และ invariants. เขียน Python reference ของ RFM ที่ใช้ตรวจเทียบ Spark. ใช้ datetime.date และ set สำหรับ invoice; input valid แล้ว, ไม่เปลี่ยน input, ตัดข้อมูลหลัง cutoff.

## B · Type Along
เปิด `example.py` พิมพ์ตามในไฟล์ notes.py ในบทนี้ (อย่าแก้ example); พิมพ์ 3 บรรทัด import/path bootstrap จาก example.py ด้วยเมื่อมี import common. รันจาก root `py -3.12 -B levels/L10/notes.py` หรือทดลอง `example.py`.

```python
from datetime import date
cutoff=date.fromisoformat('2026-12-06')
last=date.fromisoformat('2026-12-04')
print((cutoff-last).days)
print(len({'I1','I1','I2'}))
```

ผล 2 และ 2. set เก็บ invoice ไม่ซ้ำ; timedelta.days ให้จำนวนวัน. คำนวณ monetary จากทุก line ไม่ใช่เฉพาะล่าสุด.

## C · Predict and modify
สร้างข้อมูลใหม่ที่มีหลาย line ในใบเสร็จเดียวกัน, future date, และลูกค้าใหม่; ตรวจผลด้วยมือและเทียบ SQL/PySpark. เขียน README อธิบาย invariants และข้อจำกัด.

## D · Guided practice / E · Independent
mart(rows,as_of) คืน list ของ tuple (customer,recency_days,frequency,monetary) เรียง customer. rows ใช้ key customer,day,invoice,quantity,price; day ISO, quantity/price int; ตัด future. นำไปเทียบ L08.
เปิด `exercise.py` แก้ TODO เท่านั้น. ลองเองก่อนอ่าน hints.md.

## F · Debug and check
`py -3.12 -B check.py L10`. หาก FAIL อ่านข้อผิดพลาด ตรวจชนิดข้อมูล, จำนวนแถว, key และ output contract. ห้ามแก้ test.py หรือ hardcode fixture. ไม่ต้องติดตั้ง package.

## G · Mastery
ผ่าน check แล้วเขียนอธิบาย input, processing, output, edge case หนึ่งกรณี และทำโจทย์ C โดยไม่ดูเฉลย. บันทึก progress.md. ทบทวนวันถัดไป.
