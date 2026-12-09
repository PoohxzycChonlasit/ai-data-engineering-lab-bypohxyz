"""A10 Example: Fixed-size word chunking with overlap."""
words = ["data", "engineering", "builds", "reliable", "pipelines", "for", "ai"]
size, overlap = 3, 1
chunks = [words[i : i + size] for i in range(0, len(words), size - overlap) if i + size <= len(words)]
print(chunks)
