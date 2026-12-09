# เรียนกับครูอย่างไร (8 ชั่วโมงต่อวัน)

เป้าหมายคือสร้างความสามารถที่นำไปใช้ได้ ไม่ใช่ทำจำนวนไฟล์ให้มากที่สุด. ทุกบทใช้ 7 ขั้น: Understand → Type Along → Predict/Modify → Guided TODO → Independent → Debug → Explain/Recall. เริ่มจากตัวอย่างที่มีคำตอบ จากนั้นค่อยลดคำใบ้. หากเข้าใจอยู่แล้วให้ทำโจทย์ transfer ก่อนและข้ามได้เมื่อผ่าน.

## ครั้งแรกใน VS Code
เปิด Explorer ด้านซ้าย → `levels/L01/lesson.md` → กด Ctrl+Shift+V เปิด Markdown preview. เปิด Terminal ด้วย Ctrl+` (backtick). ตรวจ working directory ด้วย `Get-Location` และ `Get-ChildItem`. ต้องเห็น README.md และ check.py. เลือก interpreter ด้วย Ctrl+Shift+P → Python: Select Interpreter. หากคำสั่ง `py` ไม่มี ให้แทน `py -3.12` ด้วย `python` ที่ตรวจเวอร์ชันแล้ว. ทุกคำสั่งรันจากโฟลเดอร์ราก.

อ่านบทความทีละหัวข้อ. พิมพ์ example ด้วยมือใน `notes.py` หรือไฟล์ scratch ภายในโฟลเดอร์บท; สำหรับตัวอย่างที่ import ข้อมูล ให้รันจาก root เช่น `py -3.12 -B levels/L01/notes.py`. รัน example ก่อนแก้. ทำนายผลบนกระดาษ. จากนั้นเปิด exercise.py เติม TODO และกด Ctrl+S. ใช้ `py -3.12 -B check.py L01`. ถ้า FAIL อ่าน traceback บรรทัดท้ายและชื่อ assertion. ถ้ายังติดให้เปิด hints.md ทีละขั้น. เปิด solution.py เมื่อพยายามแล้ว จากนั้นปิดและเขียนใหม่ด้วย input อื่น. ไม่ถือว่าผ่านอิสระถ้าดูเฉลยก่อน.

## เวลาเรียน 8 ชั่วโมงสุทธิ
- 1 ชม. อ่าน/อธิบายแนวคิดและ recall จากเมื่อวาน
- 2 ชม. พิมพ์ตามและเปลี่ยนค่า
- 2 ชม. ทำโจทย์ guided และ independent
- 2 ชม. รวมโจทย์/แก้บั๊ก/ทำงาน transfer
- 1 ชม. ตรวจคำตอบและบันทึก error ที่พบ
พักระหว่างช่วงและอาหารนอกเวลา 8 ชม. ห้ามให้ AI แก้คำตอบก่อนลองเอง. เมื่อส่งผลให้ครู ส่ง ID, โค้ดของคุณ, expected/actual, error และสิ่งที่คิดว่าเกิดขึ้น; ไม่ส่งข้อมูลส่วนตัว.

## เกณฑ์ผ่าน
Check ผ่าน + อธิบาย input/process/output + ทำโจทย์เปลี่ยนบริบทโดยไม่เปิด solution + ทบทวนวันถัดไป. บันทึกใน progress.md ด้วยตนเอง: NOT_STARTED / PRACTICING / PASSED_WITH_HELP / INDEPENDENT / REVIEW_DUE. ไม่มีการให้คะแนนจากจำนวนชั่วโมง.
