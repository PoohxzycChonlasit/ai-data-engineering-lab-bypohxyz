"""L10 Type-Along Example: Date difference and RFM grain check."""
from datetime import date

d1 = date.fromisoformat("2026-12-06")
d2 = date.fromisoformat("2026-12-04")
print((d1 - d2).days)
