"""Reference Solution for A05"""


def detect_skew(keys, num_partitions):
    counts = [0] * num_partitions
    if not keys:
        return counts, 0.0
    for k in keys:
        p = sum(ord(c) for c in str(k)) % num_partitions
        counts[p] += 1
    avg = len(keys) / num_partitions
    return counts, max(counts) / avg
