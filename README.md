# Atmos AI

An intelligent weather platform powered by artificial intelligence.

## Overview

Atmos AI combines real-time weather data, modern web technologies
and AI agents to provide personalized weather insights.

## Tech Stack

### Backend

- Python 3.12
- FastAPI
- Uvicorn
- Pydantic
- Pydantic Settings
- HTTPX
- Ruff
- Pytest

### Frontend (planned)

- React
- TypeScript
- Vite
- Tailwind CSS

### Artificial Intelligence (planned)

- LLM integration
- Tool Calling
- AI Agents
- LangGraph

## Project Structure

    atmos-ai/
    ├── backend/
    ├── frontend/
    └── docs/

## Getting Started

### Backend

    cd backend
    python3.12 -m venv .venv
    source .venv/bin/activate
    python -m pip install -e ".[dev]"

### Run the Application

    python -m uvicorn app.main:app --reload

### Run Tests

    pytest -v

### Code Quality

    ruff check .
    ruff format --check .

## Project Status

Under active development.

## API Documentation

After starting the backend, the API documentation
will be available at:

- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc
- OpenAPI: http://127.0.0.1:8000/openapi.json

## Available Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | / | Application welcome message |
| GET | /health | Application health check |
| GET | /api/v1/info | Application information |
| GET | /api/v1/weather/{city} | Weather endpoint preview |

The weather endpoint currently validates request
parameters but does not retrieve live weather data.

## Environment Configuration

Copy the example environment file:

    cd backend
    cp .env.example .env

The application uses Pydantic Settings to load
and validate environment variables.

Supported environments:

- development
- staging
- production

Debug mode must be disabled in production.

Never commit real API keys or credentials.