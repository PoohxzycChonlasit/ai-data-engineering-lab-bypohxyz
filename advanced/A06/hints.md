# Hints — A06
1. ใน `__init__`: `self._snapshots = [{}]`
2. ใน `merge`: `nxt = {**self._snapshots[-1], **updates}; self._snapshots.append(nxt); return len(self._snapshots) - 1`
3. ใน `read`: `idx = -1 if version is None else version; return dict(self._snapshots[idx])`
