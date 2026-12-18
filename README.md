# Lockly AI Support Bot (RAG System)

A production-ready, locally hosted Retrieval-Augmented Generation (RAG) chatbot for enterprise customer support. It ingests company documentation, builds a semantic vector database, and returns accurate answers with strict hallucination guardrails.

## Key Features
- Zero External API Costs: runs 100% locally via Ollama.
- Semantic Search: ChromaDB plus nomic-embed-text match meaning, not just keywords.
- Strict Guardrails: if the answer is not in the retrieved context, the bot falls back to human support instead of guessing.
- CPU Optimized: uses the 3B model qwen2.5:3b for fast inference on standard hardware.

## Tech Stack
- Backend: Python, FastAPI, Uvicorn
- Vector Database: ChromaDB
- AI/LLM: Ollama (qwen2.5:3b generation, nomic-embed-text embeddings)
- Data Ingestion: Playwright web scraping

## Setup and Installation

### 1. Install Ollama and Pull Models
Install Ollama from ollama.com, then run:

    ollama pull qwen2.5:3b
    ollama pull nomic-embed-text

### 2. Setup Python Environment
Create the virtual environment and install dependencies:

    python -m venv venv
    source venv/bin/activate
    pip install fastapi uvicorn chromadb ollama playwright
    playwright install chromium

### 3. Build the Knowledge Base
Scrape the support pages and build the vector database:

    python scrape_faq.py
    python build_vector_db.py

### 4. Run and Test
Start the API server, then run the stress test in a second terminal:

    uvicorn main:app --reload
    python test_bot.py

## Project Structure
- main.py: FastAPI app handling retrieval and generation.
- build_vector_db.py: chunks, embeds, and stores documentation in ChromaDB.
- scrape_faq.py: Playwright scraper for clean Q&A extraction.
- test_bot.py: automated stress test across 15 real-world scenarios.

## Why This Architecture
Keyword search fails on synonyms and intent. Semantic vector search (RAG) understands meaning. Running locally guarantees data privacy and zero recurring API fees.

