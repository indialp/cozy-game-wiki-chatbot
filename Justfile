# Justfile for Cozy Game Wiki Chatbot
# This file automates the initial setup after cloning the repo.
# It installs project dependencies, pulls the required Ollama model, and ensures the model
# is ready before the user launches the Streamlit app.
# The app itself is not started – the user should run `streamlit run app.py` (or the
# appropriate entry point) once the justfile finishes.

# ---------- Configuration -------------------------------------------------------
# Name of the Ollama model you want to use.  Update this if you switch to a different
# model.
MODEL ?= "gpt-oss:20b"

# Optional: path to the Python virtual environment.
VENV_DIR ?= "venv"

# ---------- Helper Recipes -------------------------------------------------------
# Create a virtual environment and install Python dependencies.
# If the environment already exists, this recipe will be a no-op.
install-deps:
	@echo "Creating virtual environment in $(VENV_DIR) …"
	if [ ! -d $(VENV_DIR) ]; then
		python3 -m venv $(VENV_DIR)
	fi
	@echo "Activating virtual environment …"
	@source $(VENV_DIR)/bin/activate && pip install --upgrade pip && pip install -r requirements.txt

# Pull the required Ollama model.
# If the model is already present, this is fast.
pull-model:
	@echo "Pulling Ollama model $(MODEL) …"
	if ! ollama list | grep -q "$(MODEL)"; then
		ollama pull $(MODEL)
	else
		@echo "Model $(MODEL) already present."
	fi

# Verify that Ollama is running and the model is ready.
# This recipe exits with status 0 only when everything is ready.
check-ready:
	@echo "Checking that Ollama is running …"
	if ! curl -s http://localhost:11434/api/health | grep -q '"model":'; then
		@echo "Error: Ollama not reachable. Make sure 'ollama serve' is running." >&2
		exit 1
	fi
	@echo "Ollama is running. Checking model $(MODEL) …"
	if ! curl -s http://localhost:11434/api/models | grep -q "$(MODEL)"; then
		@echo "Error: Model $(MODEL) not found. Did you run 'ollama pull $(MODEL)'?" >&2
		exit 1
	fi
	@echo "All set!  The app can now be launched with 'streamlit run app.py'"

# Top-level recipe that runs everything in order.
setup:
	just install-deps
	just pull-model
	just check-ready

# Launch the Streamlit app
# Usage: just launch
# This will activate the virtual environment (if it exists) and start the app.
# The app will keep running until you stop it with Ctrl+C.
launch:
	@echo "Launching the Streamlit app…"
	@source $(VENV_DIR)/bin/activate && streamlit run chatbot_page.py

# Default recipe if user just types `just`.
# This will run the setup and then stop.
:
	just setup
