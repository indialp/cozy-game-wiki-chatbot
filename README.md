# Cozy Game Wiki Chatbot Companion


## Project Setup
1) Clone this repo to your local 

2) Install Ollama following the steps from their site for your machine [here](https://ollama.com/download)

3) Open a terminal with python installed. Go to the directory with cd where you cloned this repo to. Set up a python environment with the requirements.txt like shown below
    ```
    conda create --name chatbotenv --file requirements.txt
    ```

4) Have Ollama running in the background. In a terminal with your environment active, run the following to download the necessary models from Ollama on your local. You will need 2 GB of space for the LLM and 670 MB for the embedding model.
    ```
    ollama pull llama3.2:3b
    ollama pull mxbai-embed-large
    ```
5) In the terminal with your environment active, Ollama running in the background, and you are in the directory with "chatbot_page.py", run the following in the terminal to launch the app in your browser:
    ```
    streamlit run chatbot_page.py
    ```

    Please note that you must have Ollama running in the background while you have the app running. If you are facing issues where the LLM response is taking more than 30 seconds to respond, please restart the app and Ollama.

# Example questions
## Stardew Valley
1) How many days does it take for a parsnip to grow?
2) How can I catch the lava eel?
3) When can I grow and harvest corn?

## Coral Island
1) What can I use an axe for?
2) Who is Connor?
3) What is stamina fruit?

# Future improvements
1) Improve wiki data extraction quality -> provide text extraction for when data is stored as images/links/in tables
2) Provide support to use LLMs with API rather than only option to use Ollama locally
3) Provide support to extract data from wiki.gg which requires wiki account before hitting rate limit
