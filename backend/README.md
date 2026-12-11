# Atmos AI

An intelligent weather platform powered by artificial intelligence.

## Overview

Atmos AI combines real-time weather data, modern web technologies
and AI agents to provide personalized weather insights.

## Tech Stack

### Backend

- Python 3.12
- FastAPI (planned)
- Pydantic (planned)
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
    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -e ".[dev]"

### Run the Application

    python -m app.main

### Run Tests

    pytest -v

### Code Quality

    ruff check .
    ruff format --check .

## Project Status

Under active development.
