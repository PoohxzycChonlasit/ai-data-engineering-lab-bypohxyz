def detect_skew(keys, num_partitions):
    """TODO: นับจำนวน key ในแต่ละพาร์ติชันด้วย deterministic hash = sum(ord(c) for c in str(k)) % num_partitions
    คืน (counts_list, skew_ratio) โดย skew_ratio = max(counts) / (len(keys) / num_partitions) (หรือ 0.0 ถ้า keys ว่าง)
    """
    raise NotImplementedError
