# คำใบ้ Python แบบค่อยเปิด

## P01
1. เริ่ม dict ว่าง
2. ใช้ `int()` แปลง string ก่อนคูณ
3. บวกเข้ากับ `totals.get(customer, 0)`; คืน dict อย่า print

## P02
1. ใช้ `seen` set จด order id หลังตรวจว่า valid
2. แปลง `quantity` และ `price` ใน try/except
3. ทุกแถวที่ invalid หรือ duplicate เพิ่ม reject count หนึ่งครั้ง

## P03
1. สะสม actual ด้วย dict
2. ตรวจ union ของ keys ทั้งที่พบจริงและที่คาดหวัง
3. sort customer ก่อนคืนเฉพาะ mismatch

## P04
1. ตรวจ id/customer ก่อน parse amount
2. ตรวจ duplicate ก่อนรับแถวที่สอง
3. เก็บเหตุผลเป็นรายการตามลำดับแถวที่ปฏิเสธ
