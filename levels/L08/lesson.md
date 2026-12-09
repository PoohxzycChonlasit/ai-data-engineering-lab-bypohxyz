# L08 — RFM feature engineering

## A · Understand
RFM ในชุดนี้ใช้ recency_days = as_of - last purchase (น้อย = ล่าสุดกว่า), frequency = distinct invoices, monetary = ยอดรวมทุก line. ต้อง aggregate ประวัติเต็มก่อน; กำหนด as_of และตัดข้อมูลอนาคตเพื่อไม่ให้ leakage.

## B · Type Along
เปิด `example.py` พิมพ์ตามในไฟล์ notes.py ในบทนี้ (อย่าแก้ example); พิมพ์ 3 บรรทัด import/path bootstrap จาก example.py ด้วยเมื่อมี import common. รันจาก root `py -3.12 -B levels/L08/notes.py` หรือทดลอง `example.py`.

```python
from common import spark_session,spark_sales
from pyspark.sql import functions as F
s=spark_session()
try:
    df=spark_sales(s)
    df.groupBy('customer').agg(F.countDistinct('invoice').alias('frequency'),F.sum(F.col('quantity')*F.col('price')).alias('monetary')).orderBy('customer').show()
finally:s.stop()
```

A มี frequency=2 ไม่ใช่ 3 เพราะ I1 มีสอง line; monetary=180. B=2/135, C=1/200. ไม่ใช้ latest dataframe เป็น input ของยอดรวม.

## C · Predict and modify
เปลี่ยน cutoff เป็น 2026-12-03; คำนวณมือก่อนรัน. อธิบายความแตกต่างกับ recency แบบเวลาจาก earliest ในเอกสาร Gosoft.

## D · Guided practice / E · Independent
rfm(df,as_of) คืน customer,recency_days,frequency,monetary เรียง customer; day <= as_of, valid input schema จาก fixture. ไม่รวมลูกค้าไม่มีรายการ.
เปิด `exercise.py` แก้ TODO เท่านั้น. ลองเองก่อนอ่าน hints.md.

## F · Debug and check
`py -3.12 -B check.py L08`. หาก FAIL อ่านข้อผิดพลาด ตรวจชนิดข้อมูล, จำนวนแถว, key และ output contract. ห้ามแก้ test.py หรือ hardcode fixture. ต้องตรวจ PySpark/Java ก่อนตาม docs/ENVIRONMENT.md.

## G · Mastery
ผ่าน check แล้วเขียนอธิบาย input, processing, output, edge case หนึ่งกรณี และทำโจทย์ C โดยไม่ดูเฉลย. บันทึก progress.md. ทบทวนวันถัดไป.
