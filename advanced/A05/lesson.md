# A05 — Distributed Computing, Partitioning & Data Skew

> **ขอบเขต**: Supplementary / Distributed Systems & Spark Performance Concepts (Offline Simulation)

## 1. What & Why
- **Hash Partitioning**: กระจายข้อมูลลง `P` พาร์ติชันด้วย `hash(key) % P`
- **Data Skew**: เมื่อ key หนึ่งมีข้อมูลมหาศาล (Hot Key) ทำให้ 1 executor ทำงานช้ากว่าตัวอื่นหลายเท่า (Straggler Task)
- **Skew Ratio**: $\frac{\max(\text{partition\_size})}{\text{mean}(\text{partition\_size})}$ — หากสูงมากควรใช้ Salting หรือ Broadcast Join

## 2. Exercise (`detect_skew`)
เปิด `advanced/A05/exercise.py`:
- `detect_skew(keys, num_partitions)`: กระจาย `keys` ลงพาร์ติชัน `0..num_partitions-1` ด้วย `sum(ord(c) for c in str(k)) % num_partitions` (deterministic hash) คืน `(counts, skew_ratio)`

## 3. Check
- `py -3.12 -B advanced/A05/example.py`
- `py -3.12 -B check.py A05`
