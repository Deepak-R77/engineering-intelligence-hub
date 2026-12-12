from pathlib import Path
from document_loader import load_document
from chunking import chunk_text


def ingest_documents(folder_path):

    folder_path = Path(folder_path)

    if not folder_path.exists():
        raise FileNotFoundError(f"Folder not found: {folder_path}")

    if not folder_path.is_dir():
        raise ValueError(f"Path is not a folder: {folder_path}")

    all_chunks = []

    if not any(folder_path.iterdir()):
        raise ValueError("The folder is empty.")

    for file_path in folder_path.iterdir():

        if file_path.suffix.lower() in [".txt", ".pdf"]:

            try:
                document, source = load_document(file_path)

                chunks = chunk_text(
                    document,
                    chunk_size=50,
                    overlap_sentences=1,
                    source=source
                )

                all_chunks.extend(chunks)

                print(f"Successfully processed: {file_path.name}")

            except Exception as error:
                print(f"Failed to process: {file_path.name}")
                print(f"Reason: {error}")

    return all_chunks


if __name__ == "__main__":

    chunks = ingest_documents("data/sample_docs")
    print("\n========== INGESTION SUMMARY ==========")
    print("Total chunks generated:", len(chunks))
    print("=======================================")