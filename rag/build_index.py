import os
import faiss
from rag.embedder import embed
from rag.chunker import chunk_text

KB_PATH = "rag/knowledge_base"
STORE_PATH = "rag/vector_store"

docs = []

# Load knowledge base files
for file in os.listdir(KB_PATH):
    if file.endswith(".md"):
        with open(os.path.join(KB_PATH, file), "r", encoding="utf-8") as f:
            docs.append(f.read())

# Chunk documents
chunks = []
for doc in docs:
    chunks.extend(chunk_text(doc))

# Create embeddings
embeddings = embed(chunks)

# Build FAISS index
dim = embeddings.shape[1]
index = faiss.IndexFlatL2(dim)
index.add(embeddings)

# Save index + docs
os.makedirs(STORE_PATH, exist_ok=True)
faiss.write_index(index, f"{STORE_PATH}/faiss.index")

with open(f"{STORE_PATH}/docs.txt", "w", encoding="utf-8") as f:
    f.write("\n---\n".join(chunks))

print("✅ FAISS index built successfully")
