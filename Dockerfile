FROM ollama/ollama:latest

RUN apt-get update \
    && apt-get install -y --no-install-recommends python3 python3-venv \
    && rm -rf /var/lib/apt/lists/*

# Download the model at build time, into a folder every user can read
# (Hugging Face runs the app as a non-root user)
ENV OLLAMA_MODELS=/opt/ollama/models
RUN mkdir -p /opt/ollama/models \
    && (ollama serve > /dev/null 2>&1 &) \
    && until ollama list > /dev/null 2>&1; do sleep 1; done \
    && ollama pull qwen2.5:3b \
    && chmod -R a+rwX /opt/ollama

WORKDIR /app
COPY requirements.txt .
RUN python3 -m venv /opt/venv \
    && /opt/venv/bin/pip install --no-cache-dir -r requirements.txt
ENV PATH="/opt/venv/bin:$PATH"

COPY llm.py main.py app.py menu.txt start.sh ./
RUN chmod +x start.sh

ENV LLM_PROVIDER=ollama \
    OLLAMA_MODEL=qwen2.5:3b \
    OLLAMA_HOST=http://localhost:11434 \
    HOME=/tmp

EXPOSE 7860
ENTRYPOINT ["./start.sh"]
