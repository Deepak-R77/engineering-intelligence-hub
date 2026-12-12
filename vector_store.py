
import chromadb

from embeddings import generate_embeddings, generate_query_embedding
from gemini_client import generate_answer


# Step 1: Generate embeddings for all documents
chunks, document_embeddings = generate_embeddings()


# Step 2: Connect to ChromaDB
client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(
    name="engineering_documents"
)


# Step 3: Prepare documents, IDs and metadata
texts = [chunk["text"] for chunk in chunks]

ids = [
    f"{chunk['source']}_{chunk['chunk_id']}"
    for chunk in chunks
]

metadatas = [
    {
        "source": chunk["source"],
        "chunk_id": chunk["chunk_id"]
    }
    for chunk in chunks
]

# Remove old records before refreshing the collection
existing_ids = collection.get()["ids"]

if existing_ids:
    collection.delete(ids=existing_ids)

# Step 4: Store everything in ChromaDB
collection.upsert(
    ids=ids,
    embeddings=document_embeddings.tolist(),
    documents=texts,
    metadatas=metadatas
)

print("Documents successfully stored in ChromaDB!")
print("Total documents stored:", collection.count())


# Step 5: Accept the user's question
question = input("\nAsk your engineering question: ")


# Step 6: Convert the question into an embedding
query_embedding = generate_query_embedding(question)


# Step 7: Retrieve relevant documents
results = collection.query(
    query_embeddings=[query_embedding.tolist()],
    n_results=min(5, collection.count())
)

retrieved_documents = results["documents"][0]
retrieved_metadata = results["metadatas"][0]


# Step 8: Prepare context for Gemini
context = "\n\n".join(retrieved_documents)


# Step 9: Generate the AI answer
answer = generate_answer(question, context)


# Step 10: Display answer and sources
print("\nAI Answer:")
print(answer)

print("\nSources used:")

for metadata in retrieved_metadata:
    print("-", metadata["source"])
