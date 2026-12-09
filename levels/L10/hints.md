# คำใบ้แบบไล่ระดับ (Progressive Hints — L10)

## โจทย์ที่ 1: `build_rfm_mart(rows, as_of_day)`
- **Hint 1**: ใช้ `from datetime import date` และ `as_of = date.fromisoformat(as_of_day)`
- **Hint 2**: เก็บต่อลูกค้า: `max_day[c]`, `invs[c]` (set), `monetary[c]` (int)
- **Hint 3**: `recency = (as_of - max_day[c]).days` และเรียงผลลัพธ์ด้วย `sorted(monetary)`

## โจทย์ที่ 2: `standardize_matrix(matrix)`
- **Hint 1**: ถ้า `not matrix`: คืน `[]`
- **Hint 2**: สำหรับแต่ละคอลัมน์ `j`: `col = [row[j] for row in matrix]`, `mu = sum(col)/len(col)`, `var = sum((x-mu)**2 for x in col)/len(col)`, `std = var ** 0.5`
- **Hint 3**: ถ้า `std == 0` ให้ค่ามาตรฐานเป็น `0.0` มิฉะนั้น `(row[j] - mu) / std`
