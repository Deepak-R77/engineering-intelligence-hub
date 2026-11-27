# Engineering Intelligence Hub

**An AI-powered knowledge assistant for engineering teams.**

> Project status: Under development

## Overview

Engineering Intelligence Hub is a developer-focused AI application designed to help engineering teams find information across technical documentation, code repositories, architecture documents, and incident reports.

The goal is to build a Retrieval-Augmented Generation (RAG) system that retrieves relevant engineering information and uses a Large Language Model (LLM) to generate contextual answers.

## Problem Statement

Engineering teams often spend significant time searching through documentation, source code, and historical incident reports to understand systems and troubleshoot problems.

This project aims to make that information easier to access through a single AI-powered interface.

## Planned Features

- Upload and process PDF, TXT, and Markdown documents.
- Extract and split document content into smaller chunks.
- Generate embeddings for semantic search.
- Store and retrieve information using a vector database.
- Ask questions about uploaded engineering documents.
- Generate contextual answers using an LLM.
- Display relevant source references for answers.
- Explore code repositories and incident reports.
- Provide an API and a simple user interface.

## Planned Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| FastAPI | Backend API |
| Streamlit | User interface |
| Sentence Transformers | Text embeddings |
| ChromaDB | Vector database |
| LLM API | Answer generation |
| Git and GitHub | Version control |

*The final technology choices may evolve during development.*

## How It Will Work

1. Upload engineering documents.
2. Extract and clean the text.
3. Split the text into manageable chunks.
4. Generate embeddings.
5. Store embeddings in a vector database.
6. Submit a question.
7. Retrieve relevant information.
8. Generate an answer using an LLM.
9. Display the answer with supporting sources.

## Project Goals

- Understand and implement a RAG pipeline.
- Explore semantic search and vector databases.
- Build an AI application using Python.
- Develop practical experience with backend APIs.
- Learn how to evaluate the quality of AI-generated answers.

## Development Roadmap

- [ ] Project setup and GitHub configuration
- [ ] Document ingestion
- [ ] Text extraction and chunking
- [ ] Embedding generation
- [ ] Vector database integration
- [ ] RAG pipeline implementation
- [ ] Source references
- [ ] Code repository ingestion
- [ ] FastAPI backend
- [ ] Streamlit frontend
- [ ] Testing and evaluation
- [ ] Deployment

## Author

Deepak R

[GitHub Profile](https://github.com/Deepak-R77)