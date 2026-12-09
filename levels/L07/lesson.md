# L07 — Spark window and joins

## A · Understand
Window คำนวณภายในกลุ่มโดยยังรักษา grain แถว. ROW_NUMBER เลือกอันดับแบบไม่ซ้ำ; rank อาจให้เลขซ้ำ. เลือกล่าสุดต้องมี tie-breaker เช่น line_id. อย่าตัดประวัติก่อนคำนวณยอดรวม.

## B · Type Along
เปิด `example.py` พิมพ์ตามในไฟล์ notes.py ในบทนี้ (อย่าแก้ example); พิมพ์ 3 บรรทัด import/path bootstrap จาก example.py ด้วยเมื่อมี import common. รันจาก root `py -3.12 -B levels/L07/notes.py` หรือทดลอง `example.py`.

```python
from common import spark_session,spark_sales
from pyspark.sql import functions as F, Window
s=spark_session()
try:
    df=spark_sales(s)
    w=Window.partitionBy('customer').orderBy(F.col('day').desc(),F.col('line_id').desc())
    df.withColumn('rn',F.row_number().over(w)).select('customer','line_id','rn').orderBy('customer','rn').show()
finally:s.stop()
```

A มี rn=1 ที่ line 4 และมีสองบรรทัดใบเสร็จ I1. การเลือก rn=1 ไม่ใช่การรวมยอด.

## C · Predict and modify
เปลี่ยนเป็น rank() โดยเรียง day อย่างเดียว; ดูว่าทำไมอาจได้หลายแถวต่อลูกค้า.

## D · Guided practice / E · Independent
latest(df) คืน customer,line_id ล่าสุดต่อ customer เรียง customer; tie ให้เลือก line_id สูงกว่า.
เปิด `exercise.py` แก้ TODO เท่านั้น. ลองเองก่อนอ่าน hints.md.

## F · Debug and check
`py -3.12 -B check.py L07`. หาก FAIL อ่านข้อผิดพลาด ตรวจชนิดข้อมูล, จำนวนแถว, key และ output contract. ห้ามแก้ test.py หรือ hardcode fixture. ต้องตรวจ PySpark/Java ก่อนตาม docs/ENVIRONMENT.md.

## G · Mastery
ผ่าน check แล้วเขียนอธิบาย input, processing, output, edge case หนึ่งกรณี และทำโจทย์ C โดยไม่ดูเฉลย. บันทึก progress.md. ทบทวนวันถัดไป.
