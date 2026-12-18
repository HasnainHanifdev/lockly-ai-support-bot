from fastapi import FastAPI
from pydantic import BaseModel
import ollama
import chromadb

app = FastAPI(title="Lockly AI Support Bot API", version="16.0.0 - Final Production")

class QuestionRequest(BaseModel):
    question: str

class AnswerResponse(BaseModel):
    answer: str
    source_document: str
    can_answer: bool

print("Loading Semantic Vector Database...")
client = chromadb.PersistentClient(path="./lockly_vector_db")
collection = client.get_collection(name="lockly_knowledge")

@app.post("/ask", response_model=AnswerResponse)
def ask_question(request: QuestionRequest):
    # 1. Retrieve context
    question_embedding = ollama.embeddings(model='nomic-embed-text', prompt=request.question)['embedding']
    
    results = collection.query(
        query_embeddings=[question_embedding],
        n_results=5 
    )
    
    retrieved_context = "\n\n---\n\n".join(results['documents'][0])
    
    # 2. Final Professional Prompt
    prompt = f"""
    You are a professional customer support representative for Lockly Smart Locks, a US-based security company. 
    Your tone must be polite, clear, concise, and grammatically correct.

    Read the context below and answer the user's question based *only* on this information.

    CRITICAL RULE: If the context does not contain the specific information needed to answer the question, you must reply with EXACTLY this phrase:
    "I do not have that information. Please contact our US support team at https://www.support.lockly.com/contact-us/"

    Context:
    {retrieved_context}

    User Question: {request.question}

    Professional Answer:
    """
    
    # 3. USE THE CORRECT, INSTALLED 3B MODEL
    response = ollama.chat(model='qwen2.5:3b', messages=[{'role': 'user', 'content': prompt}])
    ai_text = response['message']['content'].strip()
    
    # 4. Parse fallback
    fallback_phrase = "I do not have that information. Please contact our US support team at https://www.support.lockly.com/contact-us/"
    can_answer = fallback_phrase not in ai_text
    
    source = "Lockly Official Policy"
    if retrieved_context:
        source = retrieved_context.split('\n')[0][:60] + "..."
            
    return AnswerResponse(
        answer=ai_text, 
        source_document=source, 
        can_answer=can_answer
    )

@app.get("/")
def root():
    return {"message": "Lockly AI Support Bot API v16.0 Final Production is running"}
