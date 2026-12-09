# A02 — Mathematics, Probability & Statistics for Data & ML

> **ขอบเขต**: Core Math Foundation & Advanced ML Engineering

## 1. What, Why & Formulas
- **Mean ($\mu$) & Population Variance ($\sigma^2$)**: $\mu = \frac{1}{N}\sum x_i$, $\sigma^2 = \frac{1}{N}\sum (x_i - \mu)^2$
- **Pearson Correlation ($r$)**: วัดความสัมพันธ์เชิงเส้นระหว่างตัวแปร $X, Y$ มีค่าอยู่ใน $[-1, 1]$:
  $$r = \frac{\sum (x_i - \bar{x})(y_i - \bar{y})}{\sqrt{\sum (x_i - \bar{x})^2}\sqrt{\sum (y_i - \bar{y})^2}}$$
- **Bayes' Theorem**: $P(A|B) = \frac{P(B|A)P(A)}{P(B)}$ ใช้ประเมินความน่าจะเป็นของเหตุการณ์ (เช่น Fraud Detection เมื่อมี Base Rate ต่ำ)

## 2. Exercise (`pearson_r`, `bayes_posterior`)
เปิด `advanced/A02/exercise.py`:
1. `pearson_r(xs, ys)`: คืนค่า Pearson correlation (หากส่วนเป็น 0 คืน `0.0`)
2. `bayes_posterior(prior, likelihood, false_positive)`: คืน $P(A|B) = \frac{\text{likelihood}\cdot\text{prior}}{\text{likelihood}\cdot\text{prior} + \text{false\_positive}\cdot(1-\text{prior})}$

## 3. Check
- `py -3.12 -B advanced/A02/example.py`
- `py -3.12 -B check.py A02`
