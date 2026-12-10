# แบบฝึกแปล SQL ระหว่าง Oracle / PostgreSQL

แบบฝึกสั้นนี้ต่อจากตัวอย่างใน [DIALECTS.md](DIALECTS.md). อ่านตารางหัวข้อที่เกี่ยวข้องก่อน แล้วลองแปลเองโดยใช้ hint ก่อนเปิดเฉลย แบบฝึกตรวจการรู้จักและแปลรูปแบบ syntax เท่านั้น ไม่ได้รันบน Oracle หรือ PostgreSQL จึงไม่ยืนยันการทำงานกับ server version ใดเป็นพิเศษ

## 1. จำกัดจำนวนแถวหลังเรียงผล

คืน 5 order ล่าสุด; ถ้าวันซ้ำให้เรียง `order_id` จากมากไปน้อย แปลรูปแบบ PostgreSQL นี้เป็น Oracle 12c ขึ้นไป:

```sql
SELECT order_id, order_day
FROM orders
ORDER BY order_day DESC, order_id DESC
LIMIT 5;
```

**Hint:** คง `ORDER BY` ไว้ทั้งหมด แล้วเปลี่ยนส่วนจำกัดจำนวนแถว

**Answer:**

```sql
SELECT order_id, order_day
FROM orders
ORDER BY order_day DESC, order_id DESC
FETCH FIRST 5 ROWS ONLY;
```

`FETCH FIRST` เป็นรูปแบบจำกัดจำนวนแถวที่ Oracle ระบุไว้สำหรับ 12c ขึ้นไป ตรวจสอบ version เป้าหมายก่อนใช้

## 2. บวกเจ็ดวัน

แปลแนวคิด “order ที่อยู่ตั้งแต่ 7 วันหลัง `start_day` เป็นต้นไป” สำหรับ PostgreSQL และ Oracle เมื่อ `start_day` เป็น DATE

**Hint:** ทั้งสองระบบบวกจำนวนเต็มกับ DATE เพื่อเพิ่มจำนวนวันได้ แต่ชนิดข้อมูลของ timestamp และ interval อาจต่างกัน

**Answer:**

```sql
-- PostgreSQL
WHERE order_day >= start_day + 7

-- Oracle DATE
WHERE order_day >= start_day + 7
```

syntax ของการบวก DATE กรณีนี้เหมือนกัน แต่ไม่ได้แปลว่าฟังก์ชันวันเวลาอื่นจะใช้ข้ามระบบได้ทั้งหมด ตรวจชนิดข้อมูลและกติกา interval สำหรับ timestamp ก่อน

## 3. ค้นชื่อโดยไม่แยกตัวพิมพ์เล็ก/ใหญ่

ค้น customer `alice` โดยไม่สนตัวพิมพ์เล็กหรือใหญ่

**Hint:** PostgreSQL มี `ILIKE`; Oracle สามารถแปลงทั้งสองค่าก่อนเปรียบเทียบได้

**Answer:**

```sql
-- PostgreSQL
WHERE customer_name ILIKE 'alice'

-- Oracle
WHERE LOWER(customer_name) = LOWER('alice')
```

พฤติกรรม collation และ index แตกต่างกัน ตัวอย่างนี้แสดง syntax ที่อ่านง่าย ไม่ใช่คำแนะนำด้าน performance

## 4. ลูกค้าที่มีรายการ paid แต่ไม่มี refund

Translate the set difference below for broadly compatible Oracle releases and for PostgreSQL:

```sql
SELECT customer_id FROM orders WHERE status = 'paid'
EXCEPT
SELECT customer_id FROM orders WHERE status = 'refunded';
```

**Hint:** Oracle ใช้คำอีกแบบสำหรับ set difference; set operator จะตัดค่าซ้ำ เว้นแต่ระบุรูปแบบ `ALL`

**Answer:**

```sql
-- Oracle releases before the EXCEPT synonym
SELECT customer_id FROM orders WHERE status = 'paid'
MINUS
SELECT customer_id FROM orders WHERE status = 'refunded';

-- PostgreSQL
SELECT customer_id FROM orders WHERE status = 'paid'
EXCEPT
SELECT customer_id FROM orders WHERE status = 'refunded';
```

Oracle Database 23 ระบุ `EXCEPT` เป็นคำพ้องด้วย ตรวจ server version ของ assessment เมื่อทราบ อย่าอนุมานจากชุดฝึกนี้
