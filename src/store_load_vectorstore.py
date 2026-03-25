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


    client = chromadb.PersistentClient(path=db_path)
    collection = client.create_collection(name=db_name)

    for i, d in enumerate(pages):
        response = ollama.embed(model="mxbai-embed-large", input=d)
        embeddings = response["embeddings"][0]
        collection.add(
            ids=[str(i)],
            embeddings=embeddings,
            documents=[d]
        )

#connect to vectorstore
def connect(db_name):
    db_path = os.path.join(chroma_base_path, db_name)
    client = chromadb.PersistentClient(path=db_path)
    collection = client.get_collection(name=db_name)
    return collection