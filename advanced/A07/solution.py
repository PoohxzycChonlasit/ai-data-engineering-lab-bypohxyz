"""Reference Solution for A07"""


def topological_order(deps):
    in_deg = {n: len(up) for n, up in deps.items()}
    down = {n: [] for n in deps}
    for n, ups in deps.items():
        for u in ups:
            down.setdefault(u, []).append(n)
            in_deg.setdefault(u, 0)

    ready = sorted([n for n, d in in_deg.items() if d == 0])
    order = []
    while ready:
        cur = ready.pop(0)
        order.append(cur)
        for nxt in down.get(cur, []):
            in_deg[nxt] -= 1
            if in_deg[nxt] == 0:
                ready.append(nxt)
                ready.sort()

    if len(order) != len(in_deg):
        raise ValueError("cycle detected")
    return order
