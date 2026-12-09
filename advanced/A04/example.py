"""A04 Example: Watermark incremental filtering."""
events = [{"ts": 1, "v": "a"}, {"ts": 5, "v": "b"}, {"ts": 8, "v": "c"}]
watermark = 4
print([e for e in events if e["ts"] > watermark])
