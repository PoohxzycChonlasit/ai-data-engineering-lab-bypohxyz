# AI Data Engineering Lab
หลักสูตรฝึกภาษาไทยด้วย VS Code ครอบคลุมพื้นฐาน Python, SQL และเส้นทาง Data Engineering ระยะยาว

> สำหรับรูปแบบและแผนฝึกแบบจับเวลา ดู [EXAM-START-HERE.md](EXAM-START-HERE.md). เนื้อหาหลักสูตรเดิมยังใช้เรียนหัวข้อทั่วไปได้

## เริ่มตรงนี้
1. แตก ZIP ไปยังโฟลเดอร์ที่มีพื้นที่เพียงพอ และเลือกตำแหน่งที่ไม่ทับโครงการเดิม
2. VS Code → File → Open Folder → ai-data-engineering-lab
3. เปิด Terminal → PowerShell ตรวจ `py -3.12 --version` ถ้าไม่มีให้ตรวจ `python --version` และเลือก interpreter ที่มีอยู่ก่อน ไม่ต้องติดตั้งซ้ำ
4. อ่าน `docs/START-HERE.md` และ `docs/CURRICULUM.md` แล้วเริ่ม `levels/L01/lesson.md`
5. ตัวอย่างคำสั่งจากโฟลเดอร์ราก: `py -3.12 -B levels/L01/example.py`, `py -3.12 -B check.py L01`
6. พิมพ์ตามใน `notes.py` ที่คุณสร้างเองก่อน แล้วแก้เฉพาะ `exercise.py`; อย่าแก้ `test.py` เพื่อให้ผ่าน

L01–L05 ใช้ Python standard library (SQL lab ใช้ SQLite ในหน่วยความจำเพื่อฝึก SQL ร่วมกัน ไม่ใช่ MySQL); มีสคริปต์ MySQL แยกใน mysql/ ให้ฝึกกับ server ที่อนุญาตเอง. L06–L09 ต้องใช้ PySpark ที่เข้ากันได้กับ Python/Java; ดู docs/ENVIRONMENT.md. L10 เป็น capstone offline. ไม่ต้องใช้ API/Cloud/ข้อมูลจริง.

## การตรวจ
`py -3.12 -B check.py L01` ตรวจคำตอบของคุณ; `py -3.12 -B check.py L01 --reference` ตรวจ solution ไม่ใช่คะแนนของคุณ. ข้อที่ยังไม่ทำควร FAIL. เมื่อผ่าน ให้เปลี่ยน input และอธิบายวิธีคิดด้วยตนเอง. L06–L09 ต้องใช้ PySpark และ Java ที่เข้ากันได้; ตรวจสภาพแวดล้อมก่อนฝึก และอย่านับว่าผ่านจนกว่าจะรัน checker ในสภาพแวดล้อมที่รองรับ.

ชุดนี้เป็นสื่อฝึก 10 บทและ Advanced Path ไม่ใช่ข้อสอบจริงหรือหลักสูตรที่รับประกันผลคัดเลือก

## บทความ
- [จากข้อมูลดิบสู่ AI](docs/ARTICLE-01.md)
- [Production Data Engineering](docs/ARTICLE-02.md)
- [AI Data Engineering และ RFM/ML/RAG](docs/ARTICLE-03.md)