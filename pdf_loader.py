import pymupdf

def extraction(file_path):
    documents = []

    with pymupdf.open(file_path) as doc:
        for page in doc:
            text = page.get_text()
            documents.append(text)

    documents = "\n".join(documents)
    return documents


document = extraction("data/sample_docs/extract.pdf")
print(document)