# Cozy Game Wiki Chatbot Companion


## Project Setup
1) Clone this repo to your local 

2) Install Ollama following the steps from their site for your machine [here](https://ollama.com/download)

3) Open a terminal with python installed. Go to the directory with cd where you cloned this repo to. Set up a python environment with the requirements.txt like shown below
    ```
    conda create --name chatbotenv --file requirements.txt
    ```

4) Run the Justfile to handle setup:
    ```bash
    just
    ```
    The Justfile will create a Python virtual environment, install dependencies, pull the required Ollama model, and verify that Ollama is running.
    If you want to use a different Ollama model, edit the `MODEL` variable in the Justfile (line 11). Once the Justfile completes, launch the app with:
    ```bash
    just launch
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
