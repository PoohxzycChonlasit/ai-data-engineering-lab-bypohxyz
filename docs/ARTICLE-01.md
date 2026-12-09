# จากข้อมูลดิบสู่ AI: ทำไมต้องเรียน SQL, Python และ Spark

ทุกระบบข้อมูลเริ่มด้วยคำถาม ไม่ใช่เครื่องมือ. ร้านค้าต้องการรู้ว่าลูกค้าคนไหนมีมูลค่าสูง จึงต้องนิยามก่อนว่า “ยอดใช้จ่าย” หมายถึงยอดสุทธิหลังคืนสินค้าหรือยอดซื้อที่สำเร็จ. ถ้าไม่ตกลงนิยาม แม้ code จะไม่มี error ก็อาจได้คำตอบผิด.

## หนึ่งแถวหมายถึงอะไร (grain)
หนึ่งแถวใน sales.csv หมายถึงรายการสินค้าในใบเสร็จ ไม่ใช่ใบเสร็จทั้งใบ. ใบเสร็จหนึ่งใบมีหลายรายการได้. ดังนั้นจำนวนแถวไม่เท่ากับจำนวนครั้งซื้อ. ถ้า join ตารางลูกค้าที่มี CustomerID ซ้ำ แถวขายจะถูกคูณและยอดเงินพอง. กำหนด line_id เป็นรหัสรายการ, invoice เป็นรหัสใบเสร็จ, customer เป็นรหัสลูกค้า. จำนวนเงินเป็น integer บาทใน fixture เพื่อให้ตรวจง่าย; งานจริงใช้ decimal หรือ minor units พร้อม currency.

## SQL: บอกว่าต้องการข้อมูลอะไร
SQL เป็น declarative language: SELECT เลือกคอลัมน์ WHERE กรองแถว GROUP BY จัดกลุ่ม HAVING กรองกลุ่ม ORDER BY จัดลำดับ. Engine เลือก execution plan. ไม่ต้องเขียนลูปอ่านทุกแถวด้วยมือ. NULL ไม่เท่ากับ 0 และ COUNT(column) ไม่นับ NULL; COUNT(*) นับแถว. LEFT JOIN เก็บแถวฝั่งซ้าย แต่ WHERE บนคอลัมน์ฝั่งขวาอาจกรองแถวที่ไม่มีคู่ทิ้ง. ตรวจ cardinality และ totals หลัง join.

## Python: บอกขั้นตอนและจัดการข้อยกเว้น
Python เหมาะสำหรับอ่านไฟล์ ตรวจ schema แปลง type ตรวจเงื่อนไขและ orchestrate. ตัวเลขใน CSV เป็นข้อความเมื่อใช้ csv.DictReader; ต้องแปลงก่อนคำนวณ. ฟังก์ชันที่รับ input คืน output ชัดเจนและไม่แก้ input ง่ายต่อการทดสอบ. หากแถวผิด schema ให้ quarantine พร้อมเหตุผลแทน silently drop. Retry ต้องไม่เพิ่มยอดซ้ำ: idempotency คือ input เดิมและ run เดิมให้ผลเชิงตรรกะเดิม.

## Spark: เมื่อปริมาณข้อมูลและความต้องการประมวลผลเพิ่มขึ้น
Spark เป็น engine แบบ distributed; PySpark เป็น Python API. Driver สร้างแผนและจัดงานให้ executors. DataFrame คือข้อมูลแบบมี schema; select/filter/withColumn สร้าง transformation และ Spark มักรอ action เช่น count/show/write จึงเริ่มประมวลผล. groupBy/join อาจต้อง shuffle ข้อมูลผ่าน network. งานขนาดเล็ก Python/SQL เดิมอาจเร็วกว่าเพราะ Spark มี overhead. local[2] ช่วยเรียน API ไม่ใช่ benchmark cluster จริง. อย่า collect/toPandas ทั้งชุดใหญ่โดยไม่จำกัดขนาด.

## AI: แปลงข้อมูลเป็น feature
RFM = Recency, Frequency, Monetary. เรากำหนด recency = จำนวนวันจากวันซื้อล่าสุดถึงวันอ้างอิง, frequency = จำนวน invoice ที่ไม่ซ้ำ, monetary = sum(quantity*price). ต้องคำนวณจากประวัติทั้งหมดก่อนเลือกแถวล่าสุด. สร้างหนึ่งแถวต่อลูกค้า. K-Means จัดกลุ่มตามระยะห่าง ไม่ทำนายอนาคตโดยตรง. หากหน่วยแต่ละ feature ต่างกันมาก ให้เรียนรู้ scaling; K-Means ไม่รับประกันว่า k ที่ elbow เป็นกลุ่มธุรกิจที่ดีที่สุด. ตรวจความเสถียรและความหมายของกลุ่ม.

## สิ่งที่วิศวกรต้องพิสูจน์
Input มี schema, keys และ data rights ที่ชัดเจน; output สอดคล้องกับ business definition; valid+reject reconciliation; totals ก่อน/หลัง join; rerun ไม่เกิด duplicate; missing/empty/invalid มี policy; รุ่นและ seed ทำซ้ำได้. เริ่มจากข้อมูลเล็กที่คำนวณมือได้แล้วเพิ่มความซับซ้อนเท่าที่จำเป็น. นี่คือเหตุผลที่ชุดฝึกใช้ข้อมูลเดียวกันหลายเครื่องมือ.
