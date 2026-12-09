# L09 — Spark ML: scaling & K-Means

## A · Understand
VectorAssembler รวม feature เป็น vector; StandardScaler เรียนรู้ scale; KMeans ลด within-cluster squared distance. k ต้องน้อยกว่าหรือเท่ากับจำนวนจุดที่เหมาะสม. fixture RFM มีลูกค้าแค่ 3 คน จึงใช้ synthetic feature vectors เพิ่มในบทนี้. cluster label ไม่มีลำดับคุณค่า.

## B · Type Along
เปิด `example.py` พิมพ์ตามในไฟล์ notes.py ในบทนี้ (อย่าแก้ example); พิมพ์ 3 บรรทัด import/path bootstrap จาก example.py ด้วยเมื่อมี import common. รันจาก root `py -3.12 -B levels/L09/notes.py` หรือทดลอง `example.py`.

```python
from common import spark_session
from pyspark.ml.feature import VectorAssembler, StandardScaler
from pyspark.ml.clustering import KMeans
s=spark_session()
try:
    df=s.createDataFrame([(1,1,10.0),(2,1,12.0),(8,5,90.0),(9,6,110.0)],['recency','frequency','monetary'])
    x=VectorAssembler(inputCols=['recency','frequency','monetary'],outputCol='features').transform(df)
    scaled=StandardScaler(inputCol='features',outputCol='scaled').fit(x).transform(x)
    model=KMeans(k=2,seed=42,featuresCol='scaled').fit(scaled)
    model.transform(scaled).select('prediction').show()
    print(model.summary.trainingCost)
finally:s.stop()
```

คาดได้ 2 กลุ่มและ trainingCost ไม่ติดลบ; ไม่ควรจำว่าเลข 0 หรือ 1 หมายถึงกลุ่มใด. scaler fit เฉพาะ train ในงานประเมินนอกตัวอย่าง.

## C · Predict and modify
ทดลอง k=2 และ 3 บน dataset ที่ใหญ่ขึ้น; จด trainingCost กับ silhouette แยกกัน. Elbow ใช้ k ที่ตรงกับ array length; range(2,10) คือ 2–9. ไม่ใช้กลุ่มเพื่อยืนยัน churn.

## D · Guided practice / E · Independent
cluster(df,k) คืน DataFrame ที่มี prediction พร้อม feature vectors; ใช้ชื่อ input recency/frequency/monetary, seed=42, scale ก่อน KMeans. valid numeric input และ k เหมาะสม.
เปิด `exercise.py` แก้ TODO เท่านั้น. ลองเองก่อนอ่าน hints.md.

## F · Debug and check
`py -3.12 -B check.py L09`. หาก FAIL อ่านข้อผิดพลาด ตรวจชนิดข้อมูล, จำนวนแถว, key และ output contract. ห้ามแก้ test.py หรือ hardcode fixture. ต้องตรวจ PySpark/Java ก่อนตาม docs/ENVIRONMENT.md.

## G · Mastery
ผ่าน check แล้วเขียนอธิบาย input, processing, output, edge case หนึ่งกรณี และทำโจทย์ C โดยไม่ดูเฉลย. บันทึก progress.md. ทบทวนวันถัดไป.
