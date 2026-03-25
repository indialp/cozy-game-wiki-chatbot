import streamlit as st
from ollama import chat
from pathlib import Path

from src.extract_wiki_content import extract_data
from src.store_load_vectorstore import store, connect
from src.retrieval_component import response_generator

#page title
st.title("Cozy Game Assistant!")

#initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

#display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

base_data_path = "vectorstores"
folder = Path(base_data_path)
gameslist = [x.stem for x in folder.iterdir() if x.is_dir()]

#sidebar
with st.sidebar:
    st.title("Cozy Game Assistant")
    st.markdown('''
        Hi! I'm your LLM-powered helper to streamline your gaming experience.
        If your game has a wiki page, I can become an expert on it and save you
        the trouble of having a ton of wiki pages open during your gaming session!
    ''')
    wikilink = st.text_input("Wiki link ending in api.php")
    game_name = st.text_input("Game name no spaces or special characters (eg stardewvalley)")
    dl_wiki = st.button("Retrieve this game's wiki data!")

    #store wiki data if button pressed and wikilink + game name provided
    if dl_wiki:
        if wikilink and game_name:
            pages = extract_data(wikilink)
            store(pages, game_name)
            gameslist.append(game_name)
            gameslist = list(set(gameslist))

    game_choice = st.selectbox("Which game should I know?",
                                 options = gameslist,
                                 placeholder = "Download wiki data first!")
    
    if game_choice:
        collection = connect(game_choice)

# Accept user input
if prompt := st.chat_input("What would you like to know?"):
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(prompt)
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        response = st.write(response_generator(prompt, collection))
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response})