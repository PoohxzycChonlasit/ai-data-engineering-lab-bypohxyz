# Common debugging — symptom → likely cause → next check

| อาการ | สาเหตุที่พบบ่อย | ตรวจ/แก้ |
|---|---|---|
| SQL `no such column` / invalid identifier | สะกดผิด, alias ใช้ผิด scope | ตรวจ schema, alias, ชื่อคอลัมน์ที่มีอยู่ใน FROM |
| ambiguous column | ชื่อซ้ำหลัง join | ระบุ `table_alias.column` |
| aggregate misuse / not GROUP BY | เลือก column ที่ไม่ aggregate | เพิ่มใน GROUP BY หรือ aggregate ให้ตรง grain |
| total สูงกว่าคาด | one-to-many join fanout | นับ row ต่อ key ก่อน/หลัง join; pre-aggregate ที่ถูก grain |
| LEFT JOIN ทำให้หายแถว | เงื่อนไขตารางขวาวางใน WHERE | ย้ายเงื่อนไขไป ON ถ้าต้องรักษา unmatched left rows |
| `= NULL` ไม่คืนแถว | NULL เป็น UNKNOWN | ใช้ `IS NULL` / `IS NOT NULL` |
| `NOT IN` คืนศูนย์แถว | inner result มี NULL | เปลี่ยนเป็น `NOT EXISTS` |
| ผลเรียงไม่คงที่ | ORDER BY ไม่ unique | เพิ่ม primary key เป็น tie-breaker |
| Python `KeyError` | dict ไม่มี key | ตรวจ input contract; `get`; validate/reject ตามข้อกำหนด |
| `ValueError` / `OverflowError` int/float | ข้อมูลไม่ใช่ตัวเลขหรือใหญ่เกินช่วงที่แปลงได้ | validate/try-except เฉพาะ parse; กำหนด reject behavior และตรวจ bool/float truncation ให้ตรง contract |
| `TypeError: NoneType` | ค่าหายถูกใช้เหมือนค่า | ตรวจ `is None`; เลือกข้าม/แทน/reject ตาม contract |
| ผลรวมซ้ำ | loop ประมวล duplicate ซ้ำ | ระบุ business key; ใช้ set/dict และกติกา keep-first/last |
| function prints but checker fails | ไม่คืนค่าด้วย `return` | คืน object/tuple ตาม signature |
| pandas `SettingWithCopy`/chained assignment | assign ผ่าน filtered view | ใช้ `.loc[mask, col] = value` หรือ `.copy()` |
| pandas merge ทำ row เพิ่ม | key ซ้ำด้านใดด้านหนึ่ง | ตรวจ `duplicated`; ใช้ `validate='one_to_one'`/`many_to_one` |
| pandas mean/count ต่าง | NA ถูกละเว้นใน aggregation | ระบุ `size` vs `count`, ตรวจ missing policy |

Debug routine: เก็บ input เล็กสุดที่ทำให้ผิด → print/inspect shape and types → เช็ก invariant ก่อน/หลังแต่ละ transform → ทดสอบ empty/duplicate/NULL/tie/boundary → แก้ต้นเหตุ → rerun regression examples.
