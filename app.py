
import streamlit as st
from pathlib import Path
import chromadb

from embeddings import generate_embeddings, generate_query_embedding
from gemini_client import generate_answer


# -----------------------------------
# 1. Page configuration
# -----------------------------------

st.set_page_config(
    page_title="Engineering Intelligence Hub",
    page_icon="🤖",
    layout="wide"
)


# -----------------------------------
# 2. Connect to ChromaDB
# -----------------------------------

client = chromadb.PersistentClient(path="./chroma_db")

collection = client.get_or_create_collection(
    name="engineering_documents"
)


# -----------------------------------
# 3. Application title
# -----------------------------------

st.title("Engineering Intelligence Hub")

st.subheader("Your AI-powered engineering knowledge assistant")

st.write(
    "Ask questions about your engineering documents."
)


# -----------------------------------
# 4. Document upload section
# -----------------------------------

st.header("Upload Engineering Documents")

uploaded_files = st.file_uploader(
    "Choose PDF or TXT files",
    type=["pdf", "txt"],
    accept_multiple_files=True
)


if st.button("Process Documents"):

    if uploaded_files:

        try:

            folder_path = Path("data/uploads")
            folder_path.mkdir(parents=True, exist_ok=True)

            # Save uploaded files
            for uploaded_file in uploaded_files:

                file_path = folder_path / Path(uploaded_file.name).name

                file_path.write_bytes(
                    uploaded_file.getbuffer()
                )

            # Generate document embeddings
            with st.spinner("Processing documents..."):

                chunks, document_embeddings = generate_embeddings(
                    folder_path
                )

                if not chunks:
                    st.warning("No readable document content found.")
                    st.stop()

                # Identify sources being processed
                processed_sources = {
                    chunk["source"] for chunk in chunks
                }

                # Get existing ChromaDB records
                existing_records = collection.get(
                    include=["metadatas"]
                )

                # Find old records belonging to these sources
                old_ids = [
                    record_id
                    for record_id, metadata in zip(
                        existing_records["ids"],
                        existing_records["metadatas"]
                    )
                    if metadata["source"] in processed_sources
                ]

                # Remove only matching old records
                if old_ids:
                    collection.delete(ids=old_ids)

                # Prepare document data
                texts = [
                    chunk["text"] for chunk in chunks
                ]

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

                # Store updated documents in ChromaDB
                collection.upsert(
                    ids=ids,
                    embeddings=document_embeddings.tolist(),
                    documents=texts,
                    metadatas=metadatas
                )

            st.success(
                f"Successfully processed {len(uploaded_files)} uploaded files!"
            )

            st.write("Total chunks stored:", collection.count())

        except Exception as error:

            st.error(f"Document processing failed: {error}")

    else:

        st.warning("Please upload at least one document.")


# -----------------------------------
# 5. Question and answer section
# -----------------------------------

st.divider()

st.header("Ask Your Engineering Question")

question = st.text_input(
    "Ask an engineering question:"
)


if st.button("Ask AI"):

    if not question.strip():

        st.warning("Please enter a question.")

    elif collection.count() == 0:

        st.warning("Please process some documents first.")

    else:

        try:

            with st.spinner("Searching engineering documents..."):

                # Convert question into an embedding
                query_embedding = generate_query_embedding(question)

                # Retrieve relevant documents
                results = collection.query(
                    query_embeddings=[query_embedding.tolist()],
                    n_results=min(5, collection.count())
                )

                retrieved_documents = results["documents"][0]

                retrieved_metadata = results["metadatas"][0]

                if not retrieved_documents:
                    st.warning("No relevant documents were found.")
                    st.stop()

                # Combine retrieved documents into context
                context = "\n\n".join(retrieved_documents)

                with st.expander("View retrieved document content"):
                    st.write(context)

                # Generate answer using Gemini
                answer = generate_answer(question, context)

            # Display answer
            st.subheader("AI Answer")

            st.write(answer)

            # Display unique sources
            st.subheader("Sources")

            unique_sources = {
                metadata["source"]
                for metadata in retrieved_metadata
            }

            for source in sorted(unique_sources):
                st.write("-", source)

        except Exception as error:

            st.error(f"Unable to generate an answer: {error}")
