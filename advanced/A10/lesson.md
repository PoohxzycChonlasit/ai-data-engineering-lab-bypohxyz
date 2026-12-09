# A10 — AI Data Pipelines: Chunking, Vector Search, RAG Eval & PII Governance

> **ขอบเขต**: Supplementary / AI Data Engineering & Production Governance (Offline Toy Corpus — ไม่เรียก Paid API)

## 1. What & Why
- **Chunking with Overlap**: แบ่งเอกสารยาวเป็นชิ้นย่อยพร้อม overlap เพื่อไม่ให้บริบทขาดตรงรอยต่อ
- **Cosine Similarity**: วัดความคล้ายของเวกเตอร์ Embedding $\cos(\theta) = \frac{u \cdot v}{\|u\|\|v\|}$
- **Recall@K**: สัดส่วนของเอกสารที่ถูกต้อง (`relevant_ids`) ที่ติดอันดับ Top-K จากการค้นหา
- **PII Masking (Governance)**: ปกปิดข้อมูลส่วนบุคคล (เช่น อีเมล) ก่อนนำไปทำ Embedding หรือส่งออก

## 2. Exercise (`cosine_similarity`, `recall_at_k`)
เปิด `advanced/A10/exercise.py`:
1. `cosine_similarity(u, v)`: คืนค่า Cosine similarity (หาก norm เป็น 0 คืน `0.0`)
2. `recall_at_k(retrieved_ids, relevant_ids, k)`: คืน `len(set(retrieved_ids[:k]) & set(relevant_ids)) / len(relevant_ids)` (หาก `relevant_ids` ว่างคืน `0.0`)

## 3. Check
- `py -3.12 -B advanced/A10/example.py`
- `py -3.12 -B check.py A10`
