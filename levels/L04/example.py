from pathlib import Path
import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
raw = ['3','oops','0']
for value in raw:
    try:
        number=int(value)
        print(number if number>0 else 'invalid')
    except ValueError:
        print('invalid')
