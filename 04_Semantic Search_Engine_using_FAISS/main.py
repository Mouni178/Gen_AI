from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

# 1. Load the embedding model
print("Loading embedding model...")

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

print("Model loaded successfully!")

# 2. Create documents
documents = [
    "Python is a popular programming language.",
    "Artificial intelligence enables machines to learn.",
    "Java is widely used for software development.",
    "Deep learning is a branch of machine learning.",
    "Data science involves analyzing and interpreting data.",
    "Natural language processing helps computers understand human language."
]

# 3. Generate document embeddings
print("\nGenerating document embeddings...")

embeddings = model.encode(
    documents,
    convert_to_numpy=True,
    normalize_embeddings=True
)

# Convert to FAISS-compatible format
embeddings = np.ascontiguousarray(embeddings, dtype=np.float32)

print("Embedding shape:", embeddings.shape)

# 4. Create FAISS index
dimension = embeddings.shape[1]

index = faiss.IndexFlatIP(dimension)

# 5. Store embeddings in FAISS
index.add(embeddings)

print("\nSemantic Search Engine is ready!")
print("Total documents:", index.ntotal)


# 6. Semantic search function
def semantic_search(query, top_k=3):

    if not query.strip():
        print("Please enter a valid query.")
        return

    # Convert query into embedding
    query_embedding = model.encode(
        [query],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    query_embedding = np.ascontiguousarray(
        query_embedding,
        dtype=np.float32
    )

    # Search FAISS index
    scores, indices = index.search(query_embedding, min(top_k, len(documents)))

    print("\nSearch Query:", query)
    print("\nTop Matching Results:")

    for rank, (score, idx) in enumerate(
        zip(scores[0], indices[0]), start=1
    ):

        if idx == -1:
            continue

        print(f"\nRank: {rank}")
        print("Document:", documents[idx])
        print(f"Similarity Score: {score:.4f}")


# 7. User interaction
while True:

    query = input("\nEnter your search query (or type 'exit'): ")

    if query.lower().strip() == "exit":
        print("Search engine closed!")
        break

    semantic_search(query)
