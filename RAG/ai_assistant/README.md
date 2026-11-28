# Generic PDF AI Assistant – Manual Retrieval

A PDF-based Retrieval-Augmented Generation (RAG) application built using Python, LangChain, and Google Gemini.

## Overview

Accepts a PDF document, retrieves relevant text chunks based on a user's question, and generates an answer using an LLM.

**Retrieval is implemented manually without using a vector database.**

## RAG Workflow

1. **PDF Loading:** Extract text using `PyPDFLoader`.
2. **Text Splitting:** Split extracted text into smaller chunks using `RecursiveCharacterTextSplitter`.
3. **Document Embeddings:** Generate embeddings for each chunk using `gemini-embedding-001`.
4. **Query Embedding:** Convert the user's question into an embedding using the same embedding model.
5. **Similarity Calculation:** Calculate cosine similarity between the query and document embeddings.
6. **Ranking:** Sort chunks by similarity score in descending order.
7. **Top-K Retrieval:** Select the top 3 matching chunks.
8. **Answer Generation:** Pass retrieved context and the user's question to Gemini to generate an answer.

## Architecture

```text
PDF Document
     |
     v
PDF Loader
     |
     v
Text Splitter
     |
     v
Document Chunks
     |
     v
Document Embeddings
     
User Question
     |
     v
Query Embedding
     |
     v
Cosine Similarity
     |
     v
Similarity Ranking
     |
     v
Top-K Retrieval
     |
     v
Retrieved Context
     |
     v
Gemini LLM
     |
     v
Generated Answer
```

## Retrieval Configuration

| Parameter | Value |
|---|---|
| Chunk size | 800 |
| Chunk overlap | 120 |
| Top-K | 3 |
| Embedding model | `gemini-embedding-001` |
| Retrieval method | Manual cosine similarity |
| Vector database | Not used |

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| LangChain | RAG components and LLM integration |
| PyPDFLoader | PDF text extraction |
| RecursiveCharacterTextSplitter | Text chunking |
| Google Gemini Embeddings | Embedding generation |
| Cosine Similarity | Similarity calculation |
| Google Gemini | Answer generation |
| LCEL | LLM chain composition |

## Key Concepts

- PDF loading and text extraction
- Recursive text splitting and chunk overlap
- Document and query embeddings
- Cosine similarity
- Similarity-based ranking
- Top-K document retrieval
- Context-grounded LLM responses

## Current Limitations

- Embeddings are maintained in application memory.
- Similarity is calculated manually against document chunks.
- Ranking is performed using Python sorting.
- No persistent vector storage.
- Retrieval quality depends on chunking, embedding quality, and similarity ranking.
