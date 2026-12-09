# L05 — ETL and idempotent batch

## A · Understand
ETL = Extract, Transform, Load. ELT ย้ายข้อมูลก่อนแปลง. งานนี้จำลอง batch ด้วยฟังก์ชัน pure; input เดิมให้ output เดิม ไม่ append ซ้ำ. ใน production ต้องจัดการ atomic publish และ transaction เพิ่ม.

## B · Type Along
เปิด `example.py` พิมพ์ตามในไฟล์ notes.py ในบทนี้ (อย่าแก้ example); พิมพ์ 3 บรรทัด import/path bootstrap จาก example.py ด้วยเมื่อมี import common. รันจาก root `py -3.12 -B levels/L05/notes.py` หรือทดลอง `example.py`.

```python
records=[{'customer':'X','amount':9},{'customer':'X','amount':2}]
def summarize(records):
    out={}
    for row in records:
        out[row['customer']]=out.get(row['customer'],0)+row['amount']
    return out
print(summarize(records)==summarize(records))
```

True แปลว่าฟังก์ชันนี้ให้ผลเหมือนเดิมเมื่อรับ input เดิม ไม่ได้พิสูจน์ว่า storage ภายนอก idempotent.

## C · Predict and modify
จำลองกรณีรัน job สองครั้งแล้ว append ลง list; สังเกตยอดซ้ำและออกแบบ overwrite/merge policy บนกระดาษ.

## D · Guided practice / E · Independent
batch(rows) รับ valid dict (quantity/price int, customer string); คืน dict {rows, total, by_customer}. ตรวจ sum ของกลุ่มเท่ากับ total; ห้าม global state และไม่แก้ input.
เปิด `exercise.py` แก้ TODO เท่านั้น. ลองเองก่อนอ่าน hints.md.

## F · Debug and check
`py -3.12 -B check.py L05`. หาก FAIL อ่านข้อผิดพลาด ตรวจชนิดข้อมูล, จำนวนแถว, key และ output contract. ห้ามแก้ test.py หรือ hardcode fixture. ไม่ต้องติดตั้ง package.

## G · Mastery
ผ่าน check แล้วเขียนอธิบาย input, processing, output, edge case หนึ่งกรณี และทำโจทย์ C โดยไม่ดูเฉลย. บันทึก progress.md. ทบทวนวันถัดไป.
