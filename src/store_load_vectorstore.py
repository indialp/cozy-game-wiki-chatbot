import chromadb
import ollama
import shutil
import os

chroma_base_path = "vectorstores"
_clients = {}  

def store(pages, db_name):
    db_path = os.path.join(chroma_base_path, db_name)
    
    # Close and remove cached client if it exists
    if db_name in _clients:
        _clients[db_name].close()
        del _clients[db_name]
    
    # delete if existing vectorstore exists with the same name (eg want to update game data)
    if os.path.exists(db_path):
        shutil.rmtree(db_path)

    #chunk pages and create vectorstore collection at that path with user specified name
    pages = chunk(pages, chunk_size=800, overlap=100)
    client = chromadb.PersistentClient(path=db_path)
    collection = client.create_collection(name=db_name)

    #embed each chunk and add to collection
    for i, d in enumerate(pages):
        response = ollama.embed(model="mxbai-embed-large", input=d)
        embeddings = response["embeddings"][0]
        collection.add(
            ids=[str(i)],
            embeddings=embeddings,
            documents=[d]
        )
    
    client.close()

#chunking - break text into 800 character chunks with 100 character overlap to preserve context for embedding model
def chunk(pages, chunk_size=800, overlap=100):
    chunks = []
    for p in pages:
        start = 0
        while start < len(p):
            end = start + chunk_size
            chunks.append(p[start:end])
            start += chunk_size - overlap
    return chunks

#connect to vectorstore collection for retrieval 
def connect(db_name):
    db_path = os.path.join(chroma_base_path, db_name)
    
    if db_name not in _clients:
        _clients[db_name] = chromadb.PersistentClient(path=db_path)
    
    client = _clients[db_name]
    collection = client.get_collection(name=db_name)
    return collection