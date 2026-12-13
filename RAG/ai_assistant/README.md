# Generic PDF AI Assistant – RAG Implementations

## Overview

A PDF-based AI assistant built using **LangChain and Google Gemini**. It demonstrates two approaches to Retrieval-Augmented Generation (RAG):

1. **Manual Retrieval** – Document embeddings and similarity search are implemented manually.
2. **Automated Retrieval** – LangChain's Vector Store handles embedding storage and similarity search.

Both approaches retrieve relevant PDF content and use Gemini to generate context-aware answers.

---

# 1. Manual Retrieval

## Workflow

1. Load PDF using `PyPDFLoader`.
2. Split document into chunks using `RecursiveCharacterTextSplitter`.
3. Generate embeddings using Google Gemini.
4. Generate an embedding for the user query.
5. Calculate cosine similarity between query and document embeddings.
6. Sort results and retrieve the Top-K relevant chunks.
7. Pass retrieved context and question to Gemini.
8. Generate the final answer using an LCEL chain.

## Architecture

```text
PDF Document
     |
     v
PyPDFLoader
     |
     v
Text Splitter
     |
     v
Document Chunks
     |
     v
Gemini Embeddings
     |
     v
Document Vectors
     |
User Question
     |
     v
Query Embedding
     |
     v
Cosine Similarity
     |
     v
Sort & Retrieve Top-K
     |
     v
Retrieved Context + Question
     |
     v
Gemini LLM
     |
     v
Final Answer
```

## Retrieval Configuration

| Parameter | Value |
|---|---|
| Chunk Size | 800 |
| Chunk Overlap | 120 |
| Top-K | 3 |
| Embedding Model | `gemini-embedding-001` |
| Similarity | Manual Cosine Similarity |
| Vector Database | Not Used |

## Key Concepts

- Document loading and text splitting
- Text embeddings
- Query embeddings
- Cosine similarity
- Top-K retrieval
- LCEL chain for answer generation

## Current Limitations

- Embeddings are stored in memory.
- Similarity calculation is implemented manually.
- Results are sorted using Python.
- No persistent vector storage.
- Retrieval quality depends on chunking, embeddings, and ranking.

---

# 2. Automated Retrieval

## Workflow

1. Load PDF using `PyPDFLoader`.
2. Split document into chunks using `RecursiveCharacterTextSplitter`.
3. Initialize LangChain's `InMemoryVectorStore`.
4. Generate and store document embeddings using Google Gemini.
5. Pass the user question to the vector store.
6. Retrieve the Top-K relevant chunks using similarity search.
7. Pass retrieved context and question to Gemini.
8. Generate the final answer using an LCEL chain.

## Architecture

```text
PDF Document
     |
     v
PyPDFLoader
     |
     v
Text Splitter
     |
     v
Document Chunks
     |
     v
InMemoryVectorStore
     |
     v
Gemini Embeddings
     |
     v
Stored Document Vectors
     |
User Question
     |
     v
Similarity Search
     |
     v
Top-K Retrieved Chunks
     |
     v
Retrieved Context + Question
     |
     v
Gemini LLM
     |
     v
Final Answer
```

## Retrieval Configuration

| Parameter | Value |
|---|---|
| Chunk Size | 100 |
| Chunk Overlap | 15 |
| Top-K | 2 |
| Embedding Model | `gemini-embedding-001` |
| Vector Store | `InMemoryVectorStore` |
| Retrieval Method | `similarity_search_with_score()` |

## Key Concepts

- LangChain Vector Stores
- `InMemoryVectorStore`
- Automatic document embedding and storage
- Semantic similarity search
- Top-K retrieval
- Separation of retrieval and answer generation

## Benefits

- No need to implement cosine similarity manually.
- No need to sort similarity scores manually.
- Vector store manages document embeddings.
- Retrieval code is simpler and easier to maintain.

## Current Limitations

- Data is stored in memory.
- Vector store is not persistent.
- Embeddings and index need to be recreated when the application restarts.
- Retrieval quality still depends on chunking and embedding quality.

---

# 3. Manual vs Automated Retrieval

| Feature | Manual Retrieval | Automated Retrieval |
|---|---|---|
| Embedding Generation | Manual | Vector Store |
| Vector Storage | In-memory Python list | InMemoryVectorStore |
| Similarity Calculation | Manual cosine similarity | Built-in |
| Result Sorting | Manual | Built-in |
| Top-K Retrieval | Manual | Built-in |
| Persistence | No | No |
| Implementation | More control | Less code |

---

## Learning Outcome

This project demonstrates how RAG works internally and how LangChain simplifies retrieval through Vector Stores.

- **Manual Retrieval:** Understand embeddings, cosine similarity, and ranking.
- **Automated Retrieval:** Understand how LangChain Vector Stores manage embeddings and semantic search.

**Note:** Both implementations use Google Gemini for embeddings and answer generation. The retrieval configurations differ, so this is a comparison of implementation approaches, not a controlled performance benchmark.