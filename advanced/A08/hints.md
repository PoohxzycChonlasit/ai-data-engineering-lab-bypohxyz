# Hints — A08
1. เก็บ `seen = set()`, `max_ts = None`, `accepted = []`, `late = []`
2. ถ้า `e["id"] in seen`: ข้ามไปเลย
3. ตรวจ `if max_ts is not None and e["event_time"] < max_ts - allowed_lateness: late.append(e["id"])` มิฉะนั้น `seen.add(e["id"]); accepted.append(e["id"]); max_ts = max(max_ts, e["event_time"])`
