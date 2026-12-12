
from sentence_transformers import SentenceTransformer

from document_ingestion import ingest_documents


# Load the embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")


def generate_embeddings(folder_path="data/sample_docs"):

    # Load chunks from the specified folder
    chunks = ingest_documents(folder_path)

    # Extract only the text from each chunk
    texts = [chunk["text"] for chunk in chunks]

    # Convert document chunks into embeddings
    document_embeddings = model.encode(texts)

    return chunks, document_embeddings

def generate_query_embedding(question):

    # Convert the user's question into an embedding
    query_embedding = model.encode(question)

    return query_embedding
if __name__ == "__main__":

    chunks, document_embeddings = generate_embeddings()

    print("Total chunks:", len(chunks))
    print("Total embeddings:", len(document_embeddings))
    print("Embedding dimensions:", len(document_embeddings[0]))

    question = "Why are payment requests failing?"

    query_embedding = generate_query_embedding(question)

    print("Query embedding dimensions:", len(query_embedding))