# Python: แบบฝึก programming

## สารบัญ

1. [`LESSON.md`](LESSON.md) — สอนทีละขั้น, contracts, examples, run/check
2. [`type_along.py`](type_along.py) — พิมพ์ตามและทำนายผล
3. [`starter.py`](starter.py) — P01–P04 แบบ guided/independent/debug
4. [`hints.md`](hints.md) — คำใบ้จากน้อยไปมาก
5. [`P05-45-MIN.md`](P05-45-MIN.md) — independent timed practice
6. `solutions.py` — เฉลย; เปิดหลังลองทำ

ใช้ Python 3.12 standard library; ไม่ต้องติดตั้ง package. จาก root รัน `py -3.12 -B exam_prep/python/type_along.py`; ตรวจคำตอบผู้เรียนด้วย `py -3.12 -B exam_prep/python/check.py exam_prep/python/starter.py`. Starter จะ FAIL จนกว่าจะเติม TODO. ตรวจ reference แยกด้วย `py -3.12 -B exam_prep/python/check.py exam_prep/python/solutions.py`.

| Task | รูปแบบ | Input → output |
|---|---|---|
| P01 | worked example | rows → ยอดต่อลูกค้า |
| P02 | guided cleaning | raw rows → ยอดและ reject count |
| P03 | independent | rows + expected → mismatch ที่ sort แล้ว |
| P04 | debugging | rows → clean records + reasons |
| P05 | 45-minute practice | paid orders → daily summaries |

Checker ใช้หลาย input และ edge cases; ให้เปลี่ยน input เองก่อนทำเครื่องหมายว่าทำได้โดยอิสระ. อย่าแก้ checker เพื่อให้ผ่าน.
