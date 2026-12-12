# Engineering Intelligence Hub

An AI-powered engineering knowledge assistant built using Retrieval-Augmented Generation (RAG). It allows users to upload engineering documents and ask questions in natural language, retrieving relevant information and generating contextual answers using Google's Gemini API.

## Project Overview

Engineering teams often spend significant time searching through technical documentation to understand systems, investigate issues and troubleshoot problems.

The Engineering Intelligence Hub aims to simplify this process by providing a centralized knowledge assistant that can retrieve relevant information from uploaded engineering documents and generate answers based on their contents.

## Key Features

- **Document Upload:** Upload PDF and TXT engineering documents.
- **PDF Text Extraction:** Extract text from standard PDF documents using PyMuPDF.
- **OCR Support:** Extract text from scanned PDFs using Tesseract OCR.
- **Text Chunking:** Split documents into smaller, overlapping sentence-based chunks.
- **Embedding Generation:** Convert document chunks and user questions into numerical vector representations using Sentence Transformers.
- **Vector Database:** Store and retrieve document embeddings using ChromaDB.
- **Semantic Search:** Retrieve relevant document content based on the meaning of a question.
- **AI-Powered Answers:** Generate contextual answers using Google's Gemini API.
- **Source Identification:** Display the source documents used to generate answers.
- **Multiple Document Support:** Process and search across multiple uploaded documents.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | User interface |
| PyMuPDF | PDF text extraction |
| Tesseract OCR | Scanned PDF text extraction |
| Sentence Transformers | Text embedding generation |
| all-MiniLM-L6-v2 | Embedding model |
| ChromaDB | Vector database |
| Google Gemini API | AI answer generation |
| Git and GitHub | Version control |

## System Architecture


flowchart TD
    A["Engineering Documents<br/>PDF / TXT"] --> B["Document Loader"]
    B --> C["Text Extraction / OCR"]
    C --> D["Text Chunking"]
    D --> E["Sentence Transformers"]
    E --> F[("ChromaDB Vector Database")]

    G["User Question"] --> H["Query Embedding"]
    H --> I["Semantic Search"]
    F --> I
    I --> J["Retrieved Context"]
    J --> K["Google Gemini API"]
    K --> L["AI Answer + Sources"]

    style F fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    style K fill:#dcfce7,stroke:#16a34a,color:#14532d


The application follows a Retrieval-Augmented Generation (RAG) architecture.

### Document Ingestion Pipeline

1. Users upload PDF or TXT documents.
2. The document loader extracts readable text.
3. OCR is used when a PDF page has no extractable text.
4. The extracted text is divided into smaller chunks.
5. Sentence Transformers generates embeddings for each chunk.
6. ChromaDB stores the chunks, embeddings and metadata.

### Question Answering Pipeline

1. The user enters an engineering question.
2. The question is converted into an embedding.
3. ChromaDB retrieves relevant document chunks through semantic search.
4. Retrieved content is provided as context to Gemini.
5. Gemini generates an answer using the retrieved context.
6. The application displays the answer and its source documents.

## Project Structure

```text
engineering-intelligence-hub/
│
├── app.py
├── document_loader.py
├── document_ingestion.py
├── chunking.py
├── embeddings.py
├── vector_store.py
├── gemini_client.py
│
├── data/
│   ├── sample_docs/
│   ├── uploads/
│   └── reference_files/
│
├── chroma_db/
├── requirements.txt
├── .gitignore
├── .env
└── README.md
```

Note: Local data folders, the database and `.env` are excluded from the public Git repository.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Deepak-R77/engineering-intelligence-hub.git

cd engineering-intelligence-hub
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Tesseract OCR

Install Tesseract OCR separately on your system.

The current Windows configuration expects it at:

```text
C:\Program Files\Tesseract-OCR\tesseract.exe
```

If Tesseract is installed elsewhere, update the executable path in `document_loader.py`.

### 5. Configure the Gemini API key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
```

Never commit your `.env` file or expose your API key publicly.

### 6. Run the application

```bash
streamlit run app.py
```

The Streamlit application will open in your browser.

## Current Project Status

The initial working RAG application is implemented, including document ingestion, PDF/TXT extraction, OCR, chunking, embeddings, vector storage, semantic retrieval and Gemini-powered question answering.

## Future Improvements

- Code repository ingestion.
- Engineering architecture diagram processing.
- Incident report integration.
- FastAPI backend.
- Retrieval quality evaluation.
- Deployment to a cloud platform.

## Author

Deepak R

[GitHub Profile](https://github.com/Deepak-R77)
