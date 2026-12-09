# คำใบ้แบบไล่ระดับ (Progressive Hints — L04)

- **Hint 1**: สร้าง `clean = []`, `rejects = []`, `seen_ids = set()`
- **Hint 2**: ใช้ `try: line_id = int(r["line_id"]); qty = int(r["quantity"]); price = int(r["price"])` แล้วจับ `except (ValueError, TypeError, KeyError): rejects.append((r, "invalid_type")); continue`
- **Hint 3**: ตรวจ `customer`/`invoice` ด้วย `str(r.get("customer", "")).strip()`, ตรวจ `qty <= 0 or price < 0`, และตรวจ `line_id in seen_ids` ก่อน `seen_ids.add(line_id)`
