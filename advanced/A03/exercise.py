def stream_high_value(rows, min_amount):
    """TODO: Generator ที่ yield แถวซึ่ง int(r['quantity']) * int(r['price']) >= min_amount"""
    raise NotImplementedError


def retry_call(fn, max_attempts=3):
    """TODO: เรียก fn() สูงสุด max_attempts ครั้ง คืนผลลัพธ์เมื่อสำเร็จ หรือ raise error สุดท้าย"""
    raise NotImplementedError
