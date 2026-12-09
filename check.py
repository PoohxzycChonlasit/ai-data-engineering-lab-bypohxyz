"""Minimal transparent checker; does not track progress or grade real exams."""
import argparse, importlib.util, sys, traceback
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def load(path,name):
    spec=importlib.util.spec_from_file_location(name,path)
    module=importlib.util.module_from_spec(spec); spec.loader.exec_module(module); return module

def main():
    p=argparse.ArgumentParser(); p.add_argument('level',choices=[f'L{i:02}' for i in range(1,11)]); p.add_argument('--reference',action='store_true'); args=p.parse_args()
    base=ROOT/'levels'/args.level
    try:
        m=load(base/('solution.py' if args.reference else 'exercise.py'),'submission')
        load(base/'test.py','verifier').verify(m)
    except ModuleNotFoundError as e:
        if e.name=='pyspark': print('BLOCKED: PySpark not available; read docs/ENVIRONMENT.md'); return 2
        traceback.print_exc(); return 1
    except Exception:
        traceback.print_exc(); print('FAIL — inspect the error; do not edit tests'); return 1
    print('PASS — reference only' if args.reference else 'PASS — automated checks only; explain and transfer before marking independent'); return 0
if __name__=='__main__': sys.exit(main())
