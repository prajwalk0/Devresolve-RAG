# DevResolve — RAG-Based Technical Troubleshooting Assistant

DevResolve is a Retrieval-Augmented Generation (RAG) project designed to help developers troubleshoot PostgreSQL-related problems using official technical documentation.

## Objective

The goal of this project is to explore how retrieval strategies, document processing, and language models can work together to generate accurate, context-aware answers supported by relevant sources.

## Development Roadmap

### Phase 1 — Document Processing

#### 1.1 Document Exploration

- [x] Collect PostgreSQL documentation
- [x] Load PDF using PyMuPDF
- [x] Inspect document metadata
- [x] Extract and analyze individual page content
- [x] Explore the table of contents (TOC)
- [x] Extract chapter titles and starting pages
- [x] Identify relevant chapters for initial retrieval
- [x] Identify potential text preprocessing challenges

#### 1.2 Document Ingestion and Preprocessing

- [x] Calculate chapter boundaries for selected chapters
- [x] Extract selected chapters programmatically
- [x] Implement a reusable PDF loader
- [x] Preserve document and page-level metadata
- [x] Analyze extracted text and identify formatting inconsistencies
- [x] Identify recurring headers and numeric footers
- [x] Implement and validate header and footer removal
- [x] Preserve printed page numbers as metadata
- [x] Normalize trailing whitespace
- [x] Preserve line breaks and technical indentation
- [x] Implement a reusable text preprocessing module
- [x] Validate preprocessing results using assertions

#### 1.3 Document Chunking

- [x] Analyze document character and word distributions
- [x] Investigate embedding model sequence length constraints
- [x] Analyze token distribution using the MPNet tokenizer
- [x] Implement token-aware recursive text splitting
- [x] Inspect chunk boundaries and overlap behavior
- [x] Preserve and enrich chunk-level metadata
- [x] Validate generated chunks against embedding model limits
- [ ] Experiment with alternative chunk sizes and overlap
- [ ] Implement a reusable document chunking module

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

- [ ] Build a REST API using FastAPI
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

### Dataset Overview

| Attribute | Details |
|-----------|---------|
| Document version | PostgreSQL 17.12 |
| Document format | PDF |
| Total pages | 3,120 |
| Table of contents entries | 3,983 |
| Numbered chapters | 69 |

### Initial Document Selection

The initial retrieval corpus will focus on chapters relevant to
database configuration, authentication, and access management.

| Chapter | Title | PDF Pages | Total Pages |
|---------|-------|-----------|-------------|
| 19 | Server Configuration | 661–749 | 89 |
| 20 | Client Authentication | 750–772 | 23 |
| 21 | Database Roles | 773–780 | 8 |
| | **Total** | | **120** |

The document collection will be expanded incrementally as the
retrieval pipeline develops.

## Project Status

Under active development.

**Current Phase:** Document Ingestion and Preprocessing