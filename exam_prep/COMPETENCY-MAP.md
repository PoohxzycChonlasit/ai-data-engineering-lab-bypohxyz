# Assessment competency map

ตารางนี้จัดสื่อฝึกตามกลุ่มทักษะที่ใช้ในเส้นทางนี้ ลำดับความสำคัญใช้วางแผนการเรียน ไม่ได้ระบุน้ำหนักคะแนนหรือยืนยันว่าสมรรถนะแต่ละข้อจะเป็นคำถามแยก

| ทักษะที่ยืนยัน | ลำดับความสำคัญ | สื่อฝึกในชุดนี้ | เกณฑ์ฝึกให้ชำนาญ (ใช้ประเมินตนเอง) |
|---|---|---|---|
| SQL | MUST KNOW | แบบฝึก Code Gaps ไล่ระดับ 48 ข้อ, mock 2 ชุด ชุดละ 16 ข้อ, คู่มือ SQL | ทำโจทย์ผสมที่ไม่เคยเห็นได้อย่างน้อย 12/16 ข้อใน 80 นาที; แก้ข้อผิดพลาดเรื่อง NULL และ fanout ได้ครบ |
| Python 3.x | MUST KNOW | P01–P05, โจทย์เขียนโปรแกรมใน mock 2 ชุด, คู่มือ Python | ทำ P05 ให้เสร็จใน 45 นาที; ผ่านกรณี invalid/duplicate/empty ที่ไม่เคยเห็น |
| Data Analysis with Python | MUST KNOW | อ่าน CSV, จัดการ missing/invalid, group/merge/reconciliation และคู่มือ pandas | กระทบยอดจำนวนแถวและยอดรวม พร้อมอธิบายนโยบายจัดการ missing/duplicate ในข้อมูลที่ไม่เคยเห็น |
| Oracle | SHOULD KNOW | ตารางเทียบ syntax, [offline translation exercises](reference/DIALECT-PRACTICE.md), hints และ answer key | แปลงตัวอย่าง FETCH, date arithmetic และ set difference ได้ โดยไม่คิดว่า syntax ของ SQLite ใช้ได้ทุกระบบ; ตรวจ version |
| PostgreSQL | SHOULD KNOW | ตารางเทียบ syntax, [offline translation exercises](reference/DIALECT-PRACTICE.md), hints และ answer key | รู้จักตัวอย่าง LIMIT, ILIKE, date operators, window functions และ EXCEPT |
| JavaScript | SHOULD KNOW | โจทย์แปลง array/object ใน `exam_prep/js/` | ผ่าน Node built-in tests สำหรับ grouping, coercion, duplicate และข้อมูลว่าง |
| Node.js | SHOULD KNOW | แบบฝึก async/await, parameterized query, Promise และ error | ผ่าน Promise กรณี resolve/reject; อธิบายได้ว่า parameters และ errors ไหลผ่านจุดใด |
| Data Science | SHOULD KNOW | descriptive statistics, missingness, mean/median, spread และการแปลผล | เลือกสถิติที่สรุปข้อมูลได้เหมาะสม บอกข้อจำกัด และไม่สรุปเหตุเป็นผลจากค่าสรุปเพียงอย่างเดียว |

**OPTIONAL:** PySpark (ไม่อยู่ในเส้นทางฝึกหลักนี้), advanced ML, clustering และ production infrastructure. ตัวอย่าง Oracle/PostgreSQL/Node ในชุดนี้เป็นการฝึก syntax และแนวคิดโดยอ้างอิงเอกสาร; ไม่มี Oracle/PostgreSQL server หรือ DB driver ที่ทดสอบไว้ การตรวจ MySQL runtime ถูกขัดขวางด้วย local policy จึงยังไม่ถือว่า verified.

## Challenge-first adaptive rule

ใช้ [guided checks](CHALLENGE-FIRST.md) หลังอ่านคำอธิบายและดู worked example ของแต่ละหัวข้อ. แต่ละสมรรถนะให้บันทึกระดับ: 0 = ยังเริ่มไม่ได้, 1 = ทำได้เมื่อมี hint, 2 = ทำได้เองและผ่านเมื่อเปลี่ยน input. ให้ข้ามคำอธิบายได้เมื่อถึงระดับ 2 **และ** อธิบาย edge case ได้อย่างน้อยหนึ่งกรณี. กลับมาฝึกหัวข้อระดับ 0/1 ในช่วงเวลาที่กำหนด. ทำ Mock A เต็มเวลาเป็น baseline; เลือก Mock B หลังทบทวนจุดผิด หรือใช้เวลานั้นซ่อมพื้นฐาน เกณฑ์เหล่านี้ใช้วางแผนการเรียน ไม่ใช่ cutoff ของบริษัท
