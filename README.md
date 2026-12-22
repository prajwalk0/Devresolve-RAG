# DevResolve — RAG-Based Technical Troubleshooting Assistant

DevResolve is a Retrieval-Augmented Generation (RAG) project designed to help developers troubleshoot PostgreSQL-related problems using official technical documentation.

## Objective

The goal of this project is to explore how retrieval strategies, document processing, and language models can work together to generate accurate, context-aware answers supported by relevant sources.

## Development Roadmap

### Phase 1 — Document Processing
- [x] Collect PostgreSQL documentation
- [ ] Implement PDF loading and text extraction
- [ ] Clean and preprocess extracted text
- [ ] Implement document chunking
- [ ] Extract and preserve metadata

### Phase 2 — Retrieval Pipeline
- [ ] Generate vector embeddings
- [ ] Integrate PostgreSQL with pgvector
- [ ] Implement semantic search
- [ ] Integrate LLM for answer generation
- [ ] Implement source citations

### Phase 3 — Advanced Retrieval
- [ ] Implement full-text search
- [ ] Implement hybrid search using Reciprocal Rank Fusion
- [ ] Implement cross-encoder reranking
- [ ] Experiment with query transformation

### Phase 4 — Evaluation
- [ ] Create an evaluation dataset
- [ ] Evaluate retrieval performance
- [ ] Compare retrieval strategies
- [ ] Evaluate answer faithfulness and relevance

### Phase 5 — API and Deployment
- [ ] Build REST API using FastAPI
- [ ] Implement logging and error handling
- [ ] Write automated tests
- [ ] Containerize using Docker
- [ ] Deploy the application

## Planned Technology Stack

- **Language:** Python
- **Document Processing:** PyMuPDF
- **Embeddings:** Hugging Face Sentence Transformers
- **Vector Store:** PostgreSQL + pgvector
- **LLM Inference:** Groq API
- **Framework:** LangChain
- **Backend:** FastAPI
- **Deployment:** Docker

## Data Source

[PostgreSQL 17 Official Documentation](https://www.postgresql.org/docs/17/)

## Project Status

Under active development.