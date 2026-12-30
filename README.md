# DevDeploy

A simple Python Flask application.

## Requirements
- Python 3.11
- Flask
- Docker

## Installation

pip install -r requirements.txt

## Run Application

python app.py

## Docker Build

docker build -t devdeploy .

## Docker Run

docker run -p 5000:5000 devdeploy
## Week 2 — Docker Compose and PostgreSQL

DevDeploy uses PostgreSQL for persistent note storage and Docker Compose to manage multiple containers.

### Architecture

- **app:** Flask REST API running on port 8000.
- **db:** PostgreSQL 16 running on internal port 5432.
- **postgres_data:** Named Docker volume for persistent storage.

### Setup

1. Copy `.env.example` to `.env`.
2. Configure your database password.
3. Start both services:

```bash
docker compose up --build -d
```

### API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Welcome message |
| GET | /notes | Retrieve saved notes |
| POST | /notes | Create a new note |
| GET | /health | Application health check |

### Docker Compose Commands

```bash
docker compose ps
docker compose logs app
docker compose down
docker compose up -d
```

### Features

- Persistent PostgreSQL database storage
- Multi-container orchestration
- Environment-based configuration
- Automatic database table creation
- Database connection retry mechanism
- REST API for creating and retrieving notes

### Security

Database credentials are stored in `.env`, which is excluded from Git and the Docker build context.

### Data Persistence

Notes survive container removal and recreation using a named Docker volume. Avoid `docker compose down -v` unless you intend to delete stored data.