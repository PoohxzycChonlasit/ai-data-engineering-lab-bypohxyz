from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from datetime import date
cutoff=date.fromisoformat('2026-12-06')
last=date.fromisoformat('2026-12-04')
print((cutoff-last).days)
print(len({'I1','I1','I2'}))
