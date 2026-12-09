# Hints — A04
1. สร้าง `state = {}`
2. ถ้า `op in ("I", "U")`: `state[e["id"]] = e["value"]`
3. ถ้า `op == "D"`: `state.pop(e["id"], None)`
