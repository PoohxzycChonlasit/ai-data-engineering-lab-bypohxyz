# Hints — A03
1. `stream_high_value`: ใช้ `for r in rows: if ...: yield r`
2. `retry_call`: วน `for attempt in range(max_attempts): try: return fn() except Exception as e: last = e` แล้ว `raise last`
