# Lockly AI Support Bot (RAG System)

A production-ready, locally hosted Retrieval-Augmented Generation (RAG) chatbot designed for enterprise customer support. This system ingests company documentation, builds a semantic vector database, and provides accurate, professional responses with strict hallucination guardrails.

## Key Features
- **Zero External API Costs**: Runs 100% locally using open-source models (Ollama).
- **Semantic Search**: Uses ChromaDB and nomic-embed-text to understand the meaning of user queries, not just keyword matching.
- **Strict Guardrails**: If the answer is not in the retrieved context, the bot safely triggers a professional fallback to human support, preventing AI hallucinations.
- **Optimized for CPU**: Carefully selected 3B parameter models (qwen2.5:3b) to ensure fast inference speeds on standard hardware without sacrificing response quality.

## Tech Stack
- **Backend**: Python, FastAPI, Uvicorn
- **Vector Database**: ChromaDB
- **AI/LLM**: Ollama (qwen2.5:3b for generation, nomic-embed-text for embeddings)
- **Data Ingestion**: Playwright (for targeted web scraping)

## Setup and Installation

### 1. Install Ollama and Pull Models
First, download and install Ollama from [ollama.com](https://ollama.com). Then, pull the required AI models:

```bash
ollama pull qwen2.5:3b
ollama pull nomic-embed-text
