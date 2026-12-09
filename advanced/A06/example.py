"""A06 Example: Immutable snapshot list."""
snapshots = [{}]
v1 = {**snapshots[-1], "A": 100}
snapshots.append(v1)
v2 = {**snapshots[-1], "A": 150, "B": 200}
snapshots.append(v2)
print("v1:", snapshots[1], "v2:", snapshots[2])
