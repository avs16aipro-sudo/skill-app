# Intelligent Skill Matcher Backend

This is the backend for the Skill Compass system. It uses **FastAPI**, **PostgreSQL**, and **pgvector** to provide a hierarchical skill tree with semantic search capabilities.

## Prerequisites
*   Docker & Docker Compose

## Quick Start

1.  **Start the System**
    ```bash
    docker-compose up -d --build
    ```
    *This starts the API (Port 8000) and the Database (Port 5432).*

2.  **Seed Data** (Optional)
    Once the server is running, populate it with sample data:
    ```bash
    # You might need to install requests first if running locally
    # pip install requests
    python seed.py
    ```

3.  **Explore the API**
    Open your browser to: [http://localhost:8000/docs](http://localhost:8000/docs)

## Key Endpoints
*   `POST /search/`: Send a query like "optimize model" to find relevant skills.
*   `GET /tree/`: View the entire knowledge graph.

## Architecture
*   `app/services.py`: Handles the AI Embedding (using `all-MiniLM-L6-v2`).
*   `app/models.py`: Defines the Schema + Vector Column.
