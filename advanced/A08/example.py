"""A08 Example: Watermark tracking."""
max_ts = 0
for ts in [10, 15, 12, 8]:
    max_ts = max(max_ts, ts)
    wm = max_ts - 3
    print(f"ts={ts}, wm={wm}, late={ts < wm}")
