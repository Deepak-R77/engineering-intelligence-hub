from pathlib import Path
import pymupdf


def load_document(file_path):
    file_path = Path(file_path)

    if not file_path.exists():
        raise FileNotFoundError("File not found")

    extension = file_path.suffix.lower()

    if extension == ".pdf":
        return extraction(file_path)

    elif extension == ".txt":
        return file_path.read_text(encoding="utf-8")

    else:
        raise ValueError("Unsupported file type")


def extraction(file_path):
    documents = []

    with pymupdf.open(file_path) as doc:
        for page in doc:
            text = page.get_text()
            documents.append(text)

    return "\n".join(documents)


document = load_document("data/sample_docs/extract.pdf")
print(document)