# Document Processor

A FastAPI-based document processing backend that extracts text from PDFs and uses local AI (Ollama) to generate summaries, keywords, and analysis.

## Features

- **PDF Text Extraction** - Upload PDFs and extract text content
- **AI-Powered Analysis** - Uses local Ollama LLM for:
  - Text summarization
  - Keyword extraction
  - Document analysis
- **PostgreSQL Database** - Stores documents and AI results
- **Pixel Art UI** - Retro gaming-style web interface

## Tech Stack

- **Backend**: FastAPI, Python 3.11
- **Database**: PostgreSQL with SQLAlchemy
- **AI**: Ollama (local LLM)
- **Frontend**: HTML/Tailwind CSS with pixel art design
- **Container**: Docker & Docker Compose

## Prerequisites

- Docker & Docker Compose
- At least 4GB available RAM (for Ollama models)

## Getting Started

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd document-processor
   ```

2. Start the services:
   ```bash
   docker compose up -d
   ```

3. Access the application:
   - Web UI: http://localhost:8000
   - API: http://localhost:8000/documents

## Configuration

| Environment Variable | Description | Default |
|---------------------|-------------|---------|
| `DATABASE_URL` | PostgreSQL connection string | `postgresql://postgres:postgres@db:5432/documents` |
| `OLLAMA_BASE_URL` | Ollama API URL | `http://ollama:11434` |

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/documents` | Upload a PDF document |
| GET | `/documents` | List all documents |
| GET | `/documents/{id}` | Get a specific document |
| DELETE | `/documents/{id}` | Delete a document |
| GET | `/documents/search/?q=...` | Search documents |

## Project Structure

```
document-processor/
├── app/
│   ├── api/routes.py         # API endpoints
│   ├── db/database.py        # Database connection
│   ├── models/document.py    # SQLAlchemy models
│   ├── schemas/document.py   # Pydantic schemas
│   ├── services/
│   │   ├── ai_service.py     # Ollama AI calls
│   │   └── pdf_service.py    # PDF extraction
│   ├── main.py               # FastAPI app
│   └── templates/index.html  # Web UI
├── uploads/                  # Uploaded PDFs
├── docker-compose.yml        # Docker services
├── Dockerfile                # App container
└── requirements.txt          # Python dependencies
```

## Models

The default model is `tinyllama` (637MB). To use a different model, update `MODEL` in `app/services/ai_service.py` and pull it:
```bash
docker exec <ollama-container> ollama pull <model-name>
```

## License

MIT