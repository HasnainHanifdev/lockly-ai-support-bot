import chromadb
import ollama

# 1. Setup the Vector Database
print("🧠 Initializing Vector Database...")
client = chromadb.PersistentClient(path="./lockly_vector_db")
collection = client.get_or_create_collection(name="lockly_knowledge")

# 2. The Smart Chunker Function
def smart_chunker(text):
    paragraphs = text.split('\n\n')
    final_chunks = []
    
    for p in paragraphs:
        p = p.strip()
        if len(p) > 1000:
            # If paragraph is too big, split it by sentences
            sentences = p.split('. ')
            current_chunk = ""
            for s in sentences:
                if len(current_chunk) + len(s) > 1000:
                    if current_chunk: final_chunks.append(current_chunk.strip())
                    current_chunk = s + ". "
                else:
                    current_chunk += s + ". "
            if current_chunk: final_chunks.append(current_chunk.strip())
        elif len(p) > 50:
            final_chunks.append(p)
            
    return final_chunks

# 3. Read and Chunk the Data
with open("curated_knowledge_base.txt", "r", encoding="utf-8") as f:
    text = f.read()

chunks = smart_chunker(text)
print(f"🚀 Generated {len(chunks)} smart chunks. Embedding them now...")

documents = []
embeddings = []
ids = []

# 4. Generate embeddings safely
for i, chunk in enumerate(chunks):
    # Safety truncate just in case
    safe_chunk = chunk[:2000] 
    
    response = ollama.embeddings(model='nomic-embed-text', prompt=safe_chunk)
    embeddings.append(response['embedding'])
    documents.append(safe_chunk)
    ids.append(f"chunk_{i}")
    
    if i % 50 == 0:
        print(f"   Processed {i}/{len(chunks)} chunks...")

# 5. Save to ChromaDB
print("💾 Saving vectors to local database...")
collection.add(
    documents=documents,
    embeddings=embeddings,
    ids=ids
)

print(f"✅ SUCCESS! Your Semantic Vector Database is built and saved!")
print(f"Total chunks stored: {collection.count()}")
