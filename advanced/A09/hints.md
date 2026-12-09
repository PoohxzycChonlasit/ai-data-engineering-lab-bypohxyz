# Hints — A09
1. คำนวณ `mu = sum(train_vals) / len(train_vals)` และ `std = (sum((x - mu)**2 for x in train_vals) / len(train_vals)) ** 0.5`
2. ห้ามนำ `test_vals` มารวมในการคำนวณ `mu` และ `std`
3. แปลงทั้งสอง list ด้วย helper `[0.0 if std == 0 else (x - mu) / std for x in vals]`
