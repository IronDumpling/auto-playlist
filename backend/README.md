# Auto Playlist Backend

FastAPI backend for the Auto Playlist Chrome Extension.

## Setup

### Prerequisites

- Python 3.11+
- Poetry

### Installation

1. Install dependencies:
```bash
poetry install
```

2. Copy environment variables:
```bash
cp .env.example .env
```

3. Update `.env` with your credentials:
   - Spotify Client ID and Secret
   - OpenAI or Anthropic API Key
   - Redis connection URL

### Running Locally

#### Option 1: Using Docker Compose (Recommended)

From the project root:
```bash
docker-compose up
```

This will start both Redis and the Backend service.

#### Option 2: Manual Setup

1. Start Redis (if not using Docker):
```bash
redis-server
```

2. Run the FastAPI server:
```bash
poetry run uvicorn app.main:app --reload
```

The API will be available at `http://localhost:8000`

### API Documentation

Once the server is running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### Testing

Run tests with:
```bash
poetry run pytest
```

### Development

Format code:
```bash
poetry run black .
poetry run ruff check .
```

Type checking:
```bash
poetry run mypy app
```
