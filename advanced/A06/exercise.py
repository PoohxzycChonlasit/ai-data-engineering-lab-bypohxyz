class VersionedTable:
    """TODO: จำลอง Immutable Snapshot Table รองรับ merge(updates) และ read(version=None)"""

    def __init__(self):
        # TODO(student): เก็บ snapshots เริ่มต้นเป็น [{}] (version 0)
        raise NotImplementedError

    def merge(self, updates):
        # TODO(student): สร้าง snapshot ใหม่จาก snapshot ล่าสุด + updates, append และคืน version index
        raise NotImplementedError

    def read(self, version=None):
        # TODO(student): คืน copy ของ snapshot ที่ version (หรือล่าสุดถ้า version is None)
        raise NotImplementedError
