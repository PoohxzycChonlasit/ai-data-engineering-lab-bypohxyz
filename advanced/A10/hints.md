# Hints — A10
1. `dot = sum(a * b for a, b in zip(u, v))`, `nu = sum(a*a for a in u)**0.5`, `nv = sum(b*b for b in v)**0.5`
2. `recall_at_k`: `hits = len(set(retrieved_ids[:k]) & set(relevant_ids))` แล้วหารด้วย `len(set(relevant_ids))`
