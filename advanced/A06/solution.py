"""Reference Solution for A06"""


class VersionedTable:
    def __init__(self):
        self._snapshots = [{}]

    def merge(self, updates):
        nxt = {**self._snapshots[-1], **updates}
        self._snapshots.append(nxt)
        return len(self._snapshots) - 1

    def read(self, version=None):
        idx = -1 if version is None else version
        return dict(self._snapshots[idx])
