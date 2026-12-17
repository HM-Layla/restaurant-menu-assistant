#!/bin/sh
set -e
ollama serve &
until ollama list > /dev/null 2>&1; do sleep 1; done
exec streamlit run app.py --server.address=0.0.0.0 --server.port=7860 --server.headless=true
