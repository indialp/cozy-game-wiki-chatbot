import chromadb
import ollama

def response_generator(query, collection):
    equery = embed_query(query)
    docs = retrieve_docs(equery, collection)

    prompt=f'''
    You are a helpful gaming assistant. Keep your responses concise while fully answering the question.
    The user you are assisting asked this question: {query}
    Use this context to answer the question: {docs}
    '''

    response = ollama.chat(
        model='mistral',
        messages=[{'role': 'user', 'content': prompt}],
    )
    return response.message.content

def retrieve_docs(equery, collection):
    #retrieve top 3 docs
    results = collection.query(
        query_embeddings=equery["embeddings"],
        n_results=3
    )
    data = results['documents'][0][0]

    return data

def embed_query(query):
    response = ollama.embed(model="mxbai-embed-large",
                            input=query)
    return response