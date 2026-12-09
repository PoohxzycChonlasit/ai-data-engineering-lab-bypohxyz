"""Reference Solution for A08"""


def process_stream(events, allowed_lateness):
    seen = set()
    max_ts = None
    accepted = []
    late = []
    for e in events:
        eid, ts = e["id"], e["event_time"]
        if eid in seen:
            continue
        if max_ts is not None and ts < max_ts - allowed_lateness:
            late.append(eid)
            continue
        seen.add(eid)
        accepted.append(eid)
        max_ts = ts if max_ts is None else max(max_ts, ts)
    return accepted, late
