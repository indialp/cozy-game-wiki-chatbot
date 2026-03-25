import chromadb
import ollama
import shutil
import os

chroma_base_path = "vectorstores"

#embed and store
def store(pages, db_name):
    db_path = os.path.join(chroma_base_path, db_name)
    if os.path.exists(db_path):
        shutil.rmtree(db_path)

    pages = chunk(pages)

    client = chromadb.PersistentClient(path=db_path)

    try:
        collection = client.create_collection(name=db_name)

        for i, d in enumerate(pages):
            response = ollama.embed(model="mxbai-embed-large", input=d)
            embeddings = response["embeddings"][0]
            collection.add(
                ids=[str(i)],
                embeddings=embeddings,
                documents=[d]
            )
    finally:
        client.close()

#chunk text
def chunk(pages, chunk_size=1000, overlap=100):
    chunks = []
    for p in pages:
        start = 0
        while start < len(p):
            end = start + chunk_size
            chunks.append(p[start:end])
            start += chunk_size - overlap
    return chunks

#connect to vectorstore
def connect(db_name):
    db_path = os.path.join(chroma_base_path, db_name)
    client = chromadb.PersistentClient(path=db_path)
    try:
        collection = client.get_collection(name=db_name)
        return collection
    finally:
        client.close()