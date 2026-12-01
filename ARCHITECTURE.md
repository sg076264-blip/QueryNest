# QueryNest — System Architecture

## 1. Overview

QueryNest is an AI-powered customer support platform built using Retrieval-Augmented Generation (RAG).

It allows businesses to upload their FAQs and knowledge documents. Customers can ask questions, and the system retrieves relevant information to generate accurate, context-grounded answers.

When the knowledge base does not contain sufficient information, QueryNest avoids generating unsupported answers and flags the question for human support.

## 2. High-Level Architecture

```mermaid
flowchart TD
    A[Admin] --> B[React Admin Dashboard]
    B --> C[FastAPI Backend]

    C --> D[Document Processing]
    D --> E[Text Extraction and Cleaning]
    E --> F[Text Chunking]
    F --> G[Embedding Generation]
    G --> H[(ChromaDB)]

    C --> I[(MongoDB)]

    J[Customer] --> K[Customer Chat Interface]
    K --> C

    C --> L[Question Embedding]
    L --> M[Vector Search]
    M --> H
    H --> N[Relevant Document Chunks]

    N --> O{Relevance Check}

    O -->|Sufficient Context| P[LLM Answer Generation]
    P --> Q[Grounded Response]

    O -->|Insufficient Context| R[Fallback Response]
    R --> S[Unanswered Question Tracking]

    Q --> I
    S --> I
```

## 3. Core Components

### A. Frontend — React + Vite

The frontend provides two primary interfaces:

- Admin Dashboard: Document uploads, conversation monitoring and unanswered question tracking.
- Customer Chat Interface: Allows customers to communicate with the AI assistant.

### B. Backend — Python + FastAPI

FastAPI handles:

- API requests and responses.
- Authentication and authorization.
- Document upload processing.
- RAG pipeline orchestration.
- LLM communication.
- Conversation management.

### C. MongoDB — Main Database

MongoDB stores:

- User and admin information.
- Business information.
- Document metadata.
- Conversation history.
- Customer messages.
- Unanswered questions.

### D. ChromaDB — Vector Database

ChromaDB stores document embeddings and associated text chunks.

It enables semantic similarity searches to retrieve information relevant to customer questions.

### E. Document Processing

PyMuPDF is used to extract text from PDF documents.

The extracted content is cleaned and divided into smaller chunks before embedding generation.

### F. LLM Integration

The LLM generates natural-language answers using retrieved knowledge-base content.

The system should not treat unrelated or insufficient retrieved information as a reliable answer.

## 4. RAG Workflow

### Knowledge Ingestion

1. Admin uploads a PDF or FAQ.
2. FastAPI receives the document.
3. PyMuPDF extracts text from PDF files.
4. Text is cleaned and divided into chunks.
5. An embedding model converts chunks into vectors.
6. Chunks and embeddings are stored in ChromaDB.
7. Document metadata is stored in MongoDB.

### Customer Query Processing

1. Customer submits a question.
2. FastAPI receives the question.
3. An embedding is generated for the question.
4. ChromaDB searches for semantically relevant chunks.
5. The retrieval layer evaluates relevance.
6. If sufficient context is found, the LLM generates a grounded response.
7. If context is insufficient, a fallback response is returned and the question is flagged for human support.
8. Conversation records are stored in MongoDB.

## 5. Input → Processing → Output

| Stage | Description |
|---|---|
| Input | Business documents, FAQs and customer questions |
| Processing | Text extraction, chunking, embeddings, vector search and LLM generation |
| Output | Context-grounded answers or human-support escalation |

## 6. Security Considerations

- JWT-based authentication.
- Role-based access control for admins and customers.
- File type and file size validation.
- Secure API endpoints.
- Environment variables for API keys and database credentials.
- Business-level data isolation.
- Validation of retrieved context before answer generation.
- Protection of customer conversation data.

## 7. Future Enhancements

- Human-agent handover.
- Multiple business knowledge bases.
- Analytics and reporting dashboard.
- Support for additional document formats.
- REST API integration with external applications.
- Improved retrieval evaluation and answer-quality monitoring.

## 8. Project Status

🚧 Architecture Planning Completed — Implementation in Progress.

**QueryNest — Where Every Question Finds an Answer.**