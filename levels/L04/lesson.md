# L04 — Data cleaning & error handling

## A · Understand
CSV เป็นข้อความ; แปลงเป็น int ด้วย try/except. กำหนด contract ก่อนตัดสินแถวเสีย. ในบทนี้ quantity > 0 และ price >= 0, ID ต้องไม่ว่าง, ID ซ้ำเก็บ valid แรก. นโยบายนี้เป็นตัวอย่าง ไม่ใช่ข้อกำหนดทุกธุรกิจ.

## B · Type Along
เปิด `example.py` พิมพ์ตามในไฟล์ notes.py ในบทนี้ (อย่าแก้ example); พิมพ์ 3 บรรทัด import/path bootstrap จาก example.py ด้วยเมื่อมี import common. รันจาก root `py -3.12 -B levels/L04/notes.py` หรือทดลอง `example.py`.

```python
raw = ['3','oops','0']
for value in raw:
    try:
        number=int(value)
        print(number if number>0 else 'invalid')
    except ValueError:
        print('invalid')
```

ผล 3, invalid, invalid. Error ไม่ควรทำให้ทั้ง batch หยุดหาก policy อนุญาตให้ quarantine.

## C · Predict and modify
ทดลอง invalid มาก่อน valid ที่ ID เดียวกัน; อธิบายเหตุใดจึงต้องเก็บ valid แรก ไม่ใช่แถวแรกเสมอ.

## D · Guided practice / E · Independent
clean(rows) คืน (valid,rejected) เป็น list ของ dict (valid เป็น dict ใหม่, quantity/price int; rejected เป็น raw row เดิมหรือสำเนาเท่ากัน). ID และ customer ต้องเป็น string ไม่ว่าง; invoice/day คงไว้ถ้ามี. ไม่เปลี่ยน input. invalid type/missing key/duplicate ให้ reject.
เปิด `exercise.py` แก้ TODO เท่านั้น. ลองเองก่อนอ่าน hints.md.

## F · Debug and check
`py -3.12 -B check.py L04`. หาก FAIL อ่านข้อผิดพลาด ตรวจชนิดข้อมูล, จำนวนแถว, key และ output contract. ห้ามแก้ test.py หรือ hardcode fixture. ไม่ต้องติดตั้ง package.

## G · Mastery
ผ่าน check แล้วเขียนอธิบาย input, processing, output, edge case หนึ่งกรณี และทำโจทย์ C โดยไม่ดูเฉลย. บันทึก progress.md. ทบทวนวันถัดไป.
