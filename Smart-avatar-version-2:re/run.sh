#!/bin/bash

# Force script to target the root directory where this file actually sits
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )"
cd "$SCRIPT_DIR" || exit 1

# Start local AI server in the background if it isn't running
if ! pgrep -x "ollama" > /dev/null; then
    echo "🚀 Starting Ollama server in the background..."
    ollama serve > /dev/null 2>&1 &
    
    # Give the server a couple of seconds to initialize before starting Python
    sleep 3
fi

# Activate local environment and launch the engine safely
source venv/bin/activate
python3 brain_engine.py

























