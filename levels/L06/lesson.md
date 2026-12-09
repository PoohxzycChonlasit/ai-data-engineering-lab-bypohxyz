# L06 — Spark DataFrame, schema, lazy evaluation

## A · Understand
SparkSession คือทางเข้า API. DataFrame มี schema. filter/select เป็น transformation; show/count เป็น action. local[2] เป็นการเรียน API ไม่ใช่ cluster benchmark.

## B · Type Along
เปิด `example.py` พิมพ์ตามในไฟล์ notes.py ในบทนี้ (อย่าแก้ example); พิมพ์ 3 บรรทัด import/path bootstrap จาก example.py ด้วยเมื่อมี import common. รันจาก root `py -3.12 -B levels/L06/notes.py` หรือทดลอง `example.py`.

```python
from common import spark_session, spark_sales
from pyspark.sql import functions as F
spark=spark_session()
try:
    df=spark_sales(spark)
    df.printSchema()
    df.filter(F.col('quantity')>=3).select('line_id',(F.col('quantity')*F.col('price')).alias('amount')).orderBy('line_id').show()
finally:
    spark.stop()
```

คาดเห็น line_id 3 amount 75 และ 5 amount 200; printSchema แสดงชนิดข้อมูล, show เป็น action. ใช้ explicit schema แทนเดาจาก CSV.

## C · Predict and modify
เทียบผลกับ L01; ใช้ explain() ดูแผนและอธิบาย transformation/action.

## D · Guided practice / E · Independent
filter_sales(df,min_qty) คืน DataFrame คอลัมน์ line_id, amount ตาม threshold เรียง line_id. ห้าม collect ภายใน transformation.
เปิด `exercise.py` แก้ TODO เท่านั้น. ลองเองก่อนอ่าน hints.md.

## F · Debug and check
`py -3.12 -B check.py L06`. หาก FAIL อ่านข้อผิดพลาด ตรวจชนิดข้อมูล, จำนวนแถว, key และ output contract. ห้ามแก้ test.py หรือ hardcode fixture. ต้องตรวจ PySpark/Java ก่อนตาม docs/ENVIRONMENT.md.

## G · Mastery
ผ่าน check แล้วเขียนอธิบาย input, processing, output, edge case หนึ่งกรณี และทำโจทย์ C โดยไม่ดูเฉลย. บันทึก progress.md. ทบทวนวันถัดไป.
