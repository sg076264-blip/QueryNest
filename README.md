# QueryNest

### Where Every Question Finds an Answer.

QueryNest is an AI-powered customer support platform that helps businesses answer customer queries using their own FAQs and knowledge documents.

Businesses can upload their support documents, and QueryNest uses Retrieval-Augmented Generation (RAG) to provide relevant, context-based answers to customer questions.

If the required information is unavailable, QueryNest avoids guessing and flags the question for human support.

## Key Features

- **Knowledge Base Management:** Upload FAQs and support documents.
- **AI-Powered Chat:** Allow customers to ask questions through a chat interface.
- **Context-Aware Responses:** Generate answers using information retrieved from uploaded documents.
- **Conversation History:** Maintain customer conversation records.
- **Admin Dashboard:** Monitor customer conversations and support activity.
- **Unanswered Questions:** Track questions that require human assistance.

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | React + Vite |
| Backend | Python + FastAPI |
| Main Database | MongoDB |
| Vector Database | ChromaDB |
| AI Integration | LLM API |
| RAG Pipeline | Custom RAG / LangChain |
| Document Processing | PyMuPDF |
| Authentication | JWT |
| Frontend Deployment | Vercel |
| Backend Deployment | Render |

## How It Works

1. Admin uploads FAQs or knowledge documents.
2. QueryNest extracts and cleans the document text.
3. Text is divided into smaller chunks.
4. Embeddings are generated and stored in ChromaDB.
5. Customer submits a question.
6. The system retrieves relevant information from the knowledge base.
7. The LLM generates an answer grounded in the retrieved information.
8. If relevant information is unavailable, the question is flagged for human support.

## System Architecture

The application consists of the following major components:

- Admin Dashboard
- Customer Chat Interface
- FastAPI Backend
- Document Processing Service
- Embedding Generation Service
- Retrieval and RAG Pipeline
- LLM Integration
- MongoDB
- ChromaDB

A detailed architecture diagram and component-level explanation are available in `ARCHITECTURE.md`.

## Project Goals

- Build a reliable AI customer support assistant.
- Reduce repetitive customer support queries.
- Provide answers grounded in business-specific knowledge.
- Prevent unsupported or fabricated AI responses.
- Enable human support when AI cannot confidently answer.

## Future Scope

- Human-agent handover.
- Multiple business knowledge bases.
- Customer support analytics.
- Multi-tenant architecture.
- Integration with other applications through REST APIs.

## Project Status

🚧 Under Development

---

**QueryNest — Where Every Question Finds an Answer.**