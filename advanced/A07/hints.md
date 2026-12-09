# Hints — A07
1. คำนวณ `in_degree[node] = len(upstream)` และสร้าง `downstream` adjacency list
2. ใช้ `ready = sorted([n for n, d in in_degree.items() if d == 0])`
3. ดึงตัวแรกออก ลด `in_degree` ของ downstream หากเหลือ 0 ให้ใส่เข้า `ready` แล้ว sort; ถ้า `len(order) != len(deps)` ให้ `raise ValueError("cycle detected")`
