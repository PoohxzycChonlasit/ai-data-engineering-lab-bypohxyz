# Hints — A05
1. สร้าง `counts = [0] * num_partitions`
2. ถ้า `not keys`: คืน `(counts, 0.0)`
3. วน `for k in keys: counts[sum(ord(c) for c in str(k)) % num_partitions] += 1` แล้วคำนวณ `max(counts) / (len(keys) / num_partitions)`
