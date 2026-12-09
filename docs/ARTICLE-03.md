# AI Data Engineering: ข้อมูลที่ดีไม่ได้แปลว่าโมเดลดีโดยอัตโนมัติ
## Feature engineering และ RFM
ข้อมูลต้นทางเป็น line items. RFM แปลงเป็น customer-level features; as-of date เป็นขอบเวลา. หากใช้ข้อมูลหลังวันที่ทำนาย จะเกิด future leakage. แยกการนิยาม recency, frequency, monetary ก่อนเขียน SQL/Spark; ตัวอย่างใน lab ใช้ days since last purchase, distinct invoice, sum quantity*price. ตรวจคืนสินค้าและ currency ก่อนใช้จริง.

K-Means เป็น unsupervised clustering: ให้ x_i อยู่ในกลุ่มที่ centroid ใกล้ที่สุดและปรับ centroid จากค่าเฉลี่ยของกลุ่ม. เป้าหมายลดผลรวม squared distance ภายในกลุ่ม (WSSSE). k เพิ่มขึ้นมักลด optimal WSSSE แต่ไม่ได้แปลว่ากลุ่มมีประโยชน์ขึ้น; การ fit ครั้งเดียวอาจพบ local optimum. StandardScaler ช่วยไม่ให้ feature หน่วยใหญ่ครอบงำระยะทาง; fit scaler บน train เมื่อมีการแยกชุดประเมิน. seed ช่วย reproducibility แต่ผลอาจเปลี่ยนตาม runtime/partition และ label permutation.

ตัวอย่างคำนวณมือ: จุด 1, 2, 9, 10, k=2, กลุ่ม {1,2} และ {9,10}. centroid = 1.5 และ 9.5; WSSSE = 4 × 0.25 = 1. หาก k=1 centroid=5.5; WSSSE=65. ทำนายก่อนรัน. ค่า silhouette วัด cohesion/separation โดยทั่วไปใกล้ 1 เมื่อแยกกลุ่มได้ดี แต่ต้องพิจารณา distance metric และข้อจำกัดของ sample. ไม่ใช่ accuracy แบบ supervised learning.

## Model evaluation
Classification ทำนาย label เช่น churn โดยต้องมี label และ horizon ที่ชัดเจน. Regression ทำนายค่าตัวเลข. Clustering ไม่มี label เป้าหมาย. แยก train/validation/test ตามหน่วยข้อมูลและเวลา, เลือก baseline, metric และ threshold ก่อนดูผล; ห้าม train บน test. ตรวจ drift, missing features, training-serving skew. โมเดล RFM ที่เห็นข้อมูลวันเดียวไม่อาจพิสูจน์ churn หรือ causal effect ของ promotion. ทดลองกับข้อมูลจำลองหลายวันและตรวจ stability ก่อนตีความเชิงธุรกิจ.

## RAG Data Pipeline (ส่วนเสริมระยะยาว)
AI ไม่จำเป็นต้องเป็น LLM เสมอ. RAG ต้อง ingest documents ที่มีสิทธิ์ใช้, เก็บ provenance, chunk ตามโครงสร้าง, สร้าง embedding, index, retrieve และประเมิน. Metadata เช่น document_id/version/section ช่วย citation และการลบข้อมูล. ห้ามส่งเอกสารส่วนตัวไป external API โดยไม่มีสิทธิ์. เริ่มจาก local corpus ที่เขียนเองและ lexical search ก่อนใช้ vector database; เปรียบเทียบ Recall@k กับชุดคำถามที่มี gold source. Embedding similarity ไม่เท่ากับความจริง; ต้องตรวจคำตอบและการอ้างหลักฐานด้วย. ไม่ต้องซื้อ API หรือสร้าง serving infrastructure เพื่อฝึกพื้นฐาน.

Workshop หลังสอบ: เขียนเอกสารสินค้า 6 ฉบับด้วยตัวเอง, สร้าง 12 คำถามพร้อม gold source, ทำ keyword retrieval, วัด recall@3, ตรวจ failure, ปรับ chunking/metadata แล้วเปรียบเทียบกับ baseline. ถ้าจะใช้ embedding เลือก local runtime ที่มีอยู่และได้รับอนุญาตก่อน. ทั้งหมดเป็นแผนฝึก ไม่ใช่ผลการทดลองที่ทำแล้ว.
