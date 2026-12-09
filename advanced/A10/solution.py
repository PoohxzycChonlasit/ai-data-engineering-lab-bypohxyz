"""Reference Solution for A10"""


def cosine_similarity(u, v):
    dot = sum(a * b for a, b in zip(u, v))
    nu = sum(a * a for a in u) ** 0.5
    nv = sum(b * b for b in v) ** 0.5
    return 0.0 if (nu == 0 or nv == 0) else dot / (nu * nv)


def recall_at_k(retrieved_ids, relevant_ids, k):
    rel = set(relevant_ids)
    if not rel:
        return 0.0
    return len(set(retrieved_ids[:k]) & rel) / len(rel)
