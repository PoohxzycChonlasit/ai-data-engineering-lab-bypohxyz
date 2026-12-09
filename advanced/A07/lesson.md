# A07 — Orchestration & DAG Execution (Topological Sort & Cycle Detection)

> **ขอบเขต**: Supplementary / Workflow Orchestration (Airflow / Dagster / Prefect concepts)

## 1. What & Why
- **DAG (Directed Acyclic Graph)**: กราฟแสดงลำดับความขึ้นต่อกันของงาน (Task Dependencies) ที่ **ห้ามมีวงจร (Cycle)**
- **Topological Sort (Kahn's Algorithm)**: หาลำดับการรันงานที่รับประกันว่าทุก upstream task รันเสร็จก่อน downstream task

## 2. Exercise (`topological_order`)
เปิด `advanced/A07/exercise.py`:
- `topological_order(deps)`: รับ `dict[str, list[str]]` โดย `deps[task] = [upstream_tasks...]` คืน `list[str]` ลำดับการรัน (หากมีหลาย task พร้อมรันให้เรียงตามตัวอักษรเพื่อความเป็น deterministic) และหากมี Cycle ให้ `raise ValueError("cycle detected")`

## 3. Check
- `py -3.12 -B advanced/A07/example.py`
- `py -3.12 -B check.py A07`
