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

## Project Structure
- `main.py`: FastAPI application handling the RAG pipeline (Retrieval + Generation).
- `build_vector_db.py`: Script to chunk, embed, and store documentation into ChromaDB.
- `scrape_faq.py`: Targeted Playwright scraper to extract clean Q&A pairs from support pages.
- `test_bot.py`: Automated stress-test script to validate bot accuracy across 15 real-world scenarios.

## Setup and Installation

1. **Install Ollama**: Download and install from ollama.com
2. **Pull Required Models**:
   ```bash
   ollama pull qwen2.5:3b
   ollama pull nomic-embed-text
   
   Next, set up the Python environment and install dependencies:
        python -m venv venv
	source venv/bin/activate
	pip install fastapi uvicorn chromadb ollama playwright
	playwright install chromium
	
  Now build the knowledge base by scraping the company's support documentation and    creating the semantic vector database:
  
   	python scrape_faq.py
	python build_vector_db.py
	
	Finally, start the API server and test the bot's accuracy across 15 real-world scenarios:
	
	uvicorn main:app --reload
	python test_bot.py
	
	```bash
	
