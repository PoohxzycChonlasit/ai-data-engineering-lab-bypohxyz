"""Reference Solution for A04"""


def apply_cdc(events):
    state = {}
    for e in events:
        if e["op"] in ("I", "U"):
            state[e["id"]] = e["value"]
        elif e["op"] == "D":
            state.pop(e["id"], None)
    return state
