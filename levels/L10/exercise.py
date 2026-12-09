def build_rfm_mart(rows, as_of_day):
    """Capstone TODO 1: คำนวณ Full-History RFM ต่อลูกค้า (1 row/customer)
    คืน list[dict] เรียงตาม customer ASC: [{'customer': ..., 'recency': int, 'frequency': int, 'monetary': int}, ...]
    """
    # TODO(student): คำนวณ max_day, distinct invoices, และ total monetary ต่อลูกค้า แล้วคำนวณ recency = (as_of - max_day).days
    raise NotImplementedError


def standardize_matrix(matrix):
    """Capstone TODO 2: ทำ Z-score standardization รายคอลัมน์ด้วย population std (ถ้า std == 0 คืน 0.0)"""
    # TODO(student): คำนวณ mean และ population std ต่อคอลัมน์ แล้วแปลงทุกค่าเป็น (x - mean) / std
    raise NotImplementedError
