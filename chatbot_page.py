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

#get games already downloaded
base_data_path = "vectorstores"
folder = Path(base_data_path)
gameslist = [x.stem for x in folder.iterdir() if x.is_dir()]

if "show_startup" not in st.session_state:
    st.session_state.show_startup = True
if "focus_sidebar" not in st.session_state:
    st.session_state.focus_sidebar = False
if "show_add_game" not in st.session_state:
    st.session_state.show_add_game = False

#app startup popup
if st.session_state.show_startup:
    st.info("👋 Welcome to Cozy Game Assistant!")
    
    if gameslist:
        st.markdown("**Already installed games:**")
        for game in gameslist:
            st.markdown(f"- {game}")
    else:
        st.markdown("*No games installed yet.*")
    
    st.markdown("""
        **How to add a game:**
        1. Find your game's wiki API link (ending in `api.php`)
        2. Enter it in the sidebar along with a name for the game
        3. Click **Retrieve this game's wiki data!**
        
        If you've already downloaded a game, skip this and select it from the dropdown in the sidebar.
    """)
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("➕ Add a game now", use_container_width=True):
            st.session_state.show_startup = False
            st.session_state.show_add_game = True
            st.rerun()
    with col2:
        if st.button("⏭️ Skip", use_container_width=True):
            st.session_state.show_startup = False
            st.session_state.show_add_game = False
            st.rerun()
    st.stop()  # nothing else renders while popup is showing

# sidebar
with st.sidebar:
    st.title("Cozy Game Assistant")
    st.markdown('''
        Hi! I'm your LLM-powered helper to streamline your gaming experience.
        If your game has a wiki page, I can become an expert on it and save you
        the trouble of having a ton of wiki pages open during your gaming session!
    ''')

    if st.button("➕ Add a game", use_container_width=True):
        st.session_state.show_add_game = not st.session_state.show_add_game
        st.rerun()

    # game data retrieval buttons in sidebar
    if st.session_state.show_add_game:
        wikilink = st.text_input("Wiki link ending in api.php")
        game_name = st.text_input("Game name no spaces or special characters (eg stardewvalley)")
        dl_wiki = st.button("Retrieve this game's wiki data!")

        if dl_wiki:
            if wikilink and game_name:
                pages = extract_data(wikilink)
                store(pages, game_name)
                gameslist.append(game_name)
                gameslist = list(set(gameslist))
                st.session_state.show_add_game = False
                st.rerun()
    else:
        dl_wiki = False

    #selection from dropdown for which game to query from
    game_choice = st.selectbox("Which game should I know?",
                                options=gameslist,
                                placeholder="Download wiki data first!")

    if game_choice:
        if "game_choice" not in st.session_state or st.session_state.game_choice != game_choice:
            st.session_state.game_choice = game_choice
            st.session_state.collection = connect(game_choice)
            st.session_state.messages = []
            st.session_state.messages.append({
                "role": "assistant",
                "content": f"I'm now using the **{game_choice}** wiki. Ask me anything!"
            })

# Display chat messages from history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Accept user input
if prompt := st.chat_input("What would you like to know?"):
    if "collection" not in st.session_state:
        st.warning("Please select a game first!")
    else:
        with st.chat_message("user"):
            st.markdown(prompt)
        st.session_state.messages.append({"role": "user", "content": prompt})

        #pass in prompt, collection, and chat history
        with st.chat_message("assistant"):
            response = st.write_stream(response_generator(prompt, st.session_state.collection, st.session_state.messages))
        
        if response:
            st.session_state.messages.append({"role": "assistant", "content": response})