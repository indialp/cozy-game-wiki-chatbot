import streamlit as st
from ollama import chat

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

#sidebar
with st.sidebar:
    st.title("Cozy Game Assistant")
    st.markdown('''
        Hi! I'm your LLM-powered helper to streamline your gaming experience.
        If your game has a wiki page, I can become an expert on it and save you
        the trouble of having a ton of wiki pages open during your gaming session!
    ''')
    wikilink = st.text_input("Wiki link")
    dl_wiki = st.button("Retrieve this game's wiki data!")

    game_choice = st.selectbox("Which game should I know?",
                                 options = [],
                                 placeholder = "Download wiki data first!")

def response_generator(prompt):
    response = chat(
        model='mistral',
        messages=[{'role': 'user', 'content': prompt}],
    )
    return response.message.content

# Accept user input
if prompt := st.chat_input("What would you like to know?"):
    # Display user message in chat message container
    with st.chat_message("user"):
        st.markdown(prompt)
    # Add user message to chat history
    st.session_state.messages.append({"role": "user", "content": prompt})

    # Display assistant response in chat message container
    with st.chat_message("assistant"):
        response = st.write(response_generator(prompt))
    # Add assistant response to chat history
    st.session_state.messages.append({"role": "assistant", "content": response})