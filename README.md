---
title: Restaurant Menu Assistant
emoji: 🍽️
colorFrom: green
colorTo: yellow
sdk: docker
app_port: 7860
pinned: false
---

# Restaurant Menu Assistant

![CI/CD](https://github.com/HM-Layla/restaurant-menu-assistant/actions/workflows/ci.yml/badge.svg)

An AI assistant that answers customer questions about a restaurant menu,
with an automated evaluation to measure answer quality.

## Features
- Web chat interface with Streamlit (`app.py`) and a terminal chat (`main.py`)
- Provider switch in `.env`: local **Ollama** (free) or **Claude API**, without code changes (`llm.py`)
- Automated eval: 21 questions with keyword grading (`run_eval.py`, `evals.json`)
- CI/CD with GitHub Actions: lint (ruff) and unit tests (pytest) on every push,
  then automatic deployment to Hugging Face Spaces
- Free hosting: Ollama and the model run inside the Docker container (`Dockerfile`, `start.sh`)

## Results

| Version | Model | Score |
|---|---|---|
| Baseline: menu in the prompt | qwen2.5:3b (Ollama) | 17/21 (81%) |

Failures of the baseline:
- **Categories**: misses vegan dishes when asked for vegetarian ones
- **Comparison**: wrong "cheapest starter"
- **Arithmetic**: wrong order total (and not reproducible: the same question was correct in a manual test)

## Architecture
```
git push → GitHub Actions: ruff + pytest → (if green) push to Hugging Face Space
                                                       → Docker build: Ollama + qwen2.5:3b + Streamlit
```

CI tests the code (deterministic, free). The LLM eval is run locally when the prompt or model changes,
because it is slow and its results vary between runs.

## Setup
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt -r requirements-dev.txt
cp .env.example .env   # then choose your provider
ollama pull qwen2.5:3b
```

## Usage
```bash
streamlit run app.py   # web chat on http://localhost:8501
python main.py         # terminal chat
python run_eval.py     # run the evaluation
ruff check . && pytest # lint and unit tests
```

## Limitations
- Each question is sent alone: the model does not see earlier messages, so follow-up questions do not work yet.
- The free hosting runs a 3B model on a shared CPU: answers take 10-30 seconds.

## Roadmap
- [ ] Better prompt + temperature 0
- [ ] Conversation memory for follow-up questions
- [ ] Compute totals with a tool instead of the model
- [ ] LLM-as-judge grading
- [ ] Compare with Claude Haiku
