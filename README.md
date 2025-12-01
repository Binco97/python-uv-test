# python-uv-test

Minimal FastAPI service managed with `uv`. It exposes a `/chat` endpoint that returns `{"response": "world"}` when it receives `{"message": "hello"}`.

## Prerequisites

- Python 3.10+
- [uv](https://github.com/astral-sh/uv) installed and available on your PATH

## Install Dependencies

```bash
uv sync
```

## Run Locally

```bash
uv run uvicorn python_uv_test:app --host 0.0.0.0 --port 8000
```

## Manual Testing

```bash
curl -X POST http://127.0.0.1:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message":"hello"}'
```

## Automated Tests with Coverage Reports

```bash
uv run pytest --cov=python_uv_test --cov-report=xml --cov-report=markdown --junit-xml=test-report.xml
```
