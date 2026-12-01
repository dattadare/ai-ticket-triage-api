# AI Customer Support Triage API
FastAPI microservice using local LLM inference (Ollama + Llama 3.2) and Pydantic structured outputs (`Literal` constraints + schema validation) to classify support tickets in real time.

## Run Locally
\`\`\`bash
uv sync
uv run uvicorn main:app --reload
\`\`\`
