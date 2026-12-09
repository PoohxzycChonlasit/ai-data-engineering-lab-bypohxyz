# A09 — ML Engineering: Time-Aware Split & Data Leakage Prevention

> **ขอบเขต**: Supplementary / Production ML Engineering

## 1. What & Why
- **Data Leakage**: การนำข้อมูลจากอนาคต (หรือจาก Test set) มาคำนวณ `mean`/`std` ใน `StandardScaler` ก่อนแบ่ง Train/Test ทำให้คะแนนในแล็บสูงหลอกแต่พังใน Production
- **Time-Aware Split**: สำหรับข้อมูลอนุกรมเวลา (Time-Series) ต้องแบ่งตามเวลา (`train_time < test_time`) ห้ามสุ่มสลับ (`random shuffle`)
- **Rule of Thumb**: `fit()` บน Train เท่านั้น แล้วค่อย `transform()` ทั้ง Train และ Test

## 2. Exercise (`leak_free_scale`)
เปิด `advanced/A09/exercise.py`:
- `leak_free_scale(train_vals, test_vals)`: คำนวณ `mean` และ population `std` จาก **`train_vals` เท่านั้น** แล้วแปลงทั้ง `train_vals` และ `test_vals` ด้วย `(x - train_mean) / train_std` (หาก `train_std == 0` คืน `0.0`) คืน `(scaled_train, scaled_test)`

## 3. Check
- `py -3.12 -B advanced/A09/example.py`
- `py -3.12 -B check.py A09`
