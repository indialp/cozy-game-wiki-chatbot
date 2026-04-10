import chromadb
import ollama

#main function with prompt and retrival logic to get response to user's query
def response_generator(query, collection, messages):
    equery = embed_query(query)
    docs = retrieve_docs(equery, collection)
    print("--- Retrieved docs ---")
    print(docs)
    print("--- End retrieved docs ---")
    print("Building prompt...")

    # Build history string from previous messages (last 3 to avoid context overflow)
    history = messages[-3:] if len(messages) > 3 else messages
    history_text = "\n".join([f"{m['role'].capitalize()}: {m['content']}" for m in history])

    prompt = f'''
    You are a helpful gaming assistant with knowledge about the game being discussed.
    You will be given context extracted from the game's wiki which may be incomplete, fragmented, or poorly formatted.

    Your job is to:
    1. Use the context as your primary source of truth
    2. Use your understanding of the context to fill in minor gaps in grammar or phrasing
    3. If the context contains the relevant information but is fragmented, piece it together into a clear answer
    4. Only say "I don't have enough information on that — please check the wiki directly" if the context contains absolutely nothing related to the question
    5. Never invent specific details like numbers, names, money, prices, or locations that are not in the context

    Conversation history:
    {history_text}

    Question: {query}
    Context: {docs}

    Be concise and direct. Use facts from both the context and conversation history in your answer, but do not explicitly say you derived your response from the context or conversation history.
    Only answer the question that is being currently asked.
    '''

    print("Sending to LLM...")
    stream = ollama.chat(
        model='llama3.2:3b',
        messages=[{'role': 'user', 'content': prompt}],
        stream=True,
        keep_alive=-1
    )

    print("Stream received, iterating...")
    for chunk in stream:
        content = chunk["message"]["content"]
        print(content, end="", flush=True)  # print to terminal as it arrives
        yield content

#embed query to use for cosine similarity search in vectorstore retrieval
def embed_query(query):
    response = ollama.embed(model="mxbai-embed-large", input=query, keep_alive=-1)
    return response["embeddings"][0]  # return just the vector

#return retrieved documents from vectorstore based on embedded query - returns 3 most similar contexts
def retrieve_docs(equery, collection):
    results = collection.query(
        query_embeddings=[equery],  # already a flat vector now
        n_results=3
    )
    return "\n".join(results['documents'][0])