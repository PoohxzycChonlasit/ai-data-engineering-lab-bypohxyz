# เรียนอย่างไร

> สำหรับรูปแบบและแผนฝึกแบบจับเวลา ดู [`EXAM-START-HERE.md`](../EXAM-START-HERE.md). หน้านี้อธิบายวงจรฝึกทั่วไป

เป้าหมายคือสร้างความสามารถที่นำไปใช้ได้ ไม่ใช่ทำจำนวนไฟล์ให้มากที่สุด. ทุกบทใช้ 7 ขั้น: Understand → Type Along → Predict/Modify → Guided TODO → Independent → Debug → Explain/Recall. เริ่มจากตัวอย่างที่มีคำตอบ จากนั้นค่อยลดคำใบ้. หากเข้าใจอยู่แล้วให้ทำโจทย์ transfer ก่อนและข้ามได้เมื่อผ่าน.

## ครั้งแรกใน VS Code
เปิด Explorer ด้านซ้าย → `levels/L01/lesson.md` → กด Ctrl+Shift+V เปิด Markdown preview. เปิด Terminal ด้วย Ctrl+` (backtick). ตรวจ working directory ด้วย `Get-Location` และ `Get-ChildItem`. ต้องเห็น README.md และ check.py. เลือก interpreter ด้วย Ctrl+Shift+P → Python: Select Interpreter. หากคำสั่ง `py` ไม่มี ให้แทน `py -3.12` ด้วย `python` ที่ตรวจเวอร์ชันแล้ว. ทุกคำสั่งรันจากโฟลเดอร์ราก.

อ่านบทความทีละหัวข้อ. พิมพ์ example ด้วยมือในไฟล์ scratch ของตนเอง; สำหรับตัวอย่างที่ import ข้อมูล ให้รันจาก root เช่น `py -3.12 -B levels/L01/example.py`. รัน example ก่อนแก้. ทำนายผลบนกระดาษ. จากนั้นเปิด exercise.py เติม TODO และกด Ctrl+S. ใช้ `py -3.12 -B check.py L01`. ถ้า FAIL อ่าน traceback บรรทัดท้ายและชื่อ assertion. ถ้ายังติดให้เปิด hints.md ทีละขั้น. เปิด solution.py เมื่อพยายามแล้ว จากนั้นปิดและเขียนใหม่ด้วย input อื่น. ไม่ถือว่าผ่านอิสระถ้าดูเฉลยก่อน.

## วงจรฝึกที่ปรับได้
- อ่านแนวคิดและอธิบายด้วยคำของตนเอง
- พิมพ์ตัวอย่างตามแล้วเปลี่ยน input อย่างน้อยหนึ่งจุด
- ทำโจทย์ guided ก่อนโจทย์ independent
- ตรวจผล แก้บั๊ก และลองโจทย์ที่เปลี่ยนบริบท
- พักตามความเหมาะสม และใช้ข้อมูลสังเคราะห์ในตัวอย่างที่แชร์

## เกณฑ์ทบทวน
Check ผ่าน + อธิบาย input/process/output + ทำโจทย์เปลี่ยนบริบทโดยไม่เปิด solution + ทบทวนแนวคิดภายหลัง. ตัว checker ใช้กรณีที่มองเห็นได้และไม่ยืนยันความชำนาญในโจทย์ใหม่.