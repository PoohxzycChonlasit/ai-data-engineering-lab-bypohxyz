# คำใบ้แบบไล่ระดับ (Progressive Hints — L05)

- **Hint 1**: สร้าง `unique = {}` แล้วเก็บแถวแรกของแต่ละ `int(r["line_id"])` ด้วย `if lid not in unique: unique[lid] = r`
- **Hint 2**: วนลูป `unique.values()` เพื่อสะสม `rev[day]` และ `invs[day].add(r["invoice"])`
- **Hint 3**: คืน `[(d, len(invs[d]), rev[d]) for d in sorted(rev)]`
