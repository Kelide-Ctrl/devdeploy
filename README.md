# DevDeploy

DevDeploy is a containerised notes API developed during my
remote DevOps internship at SkillMe.

The project demonstrates containerisation, database integration,
service orchestration, persistent storage and application
resilience.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Application runtime |
| Flask | REST API |
| PostgreSQL 16 | Relational database |
| Psycopg 3 | Database connectivity |
| Docker | Containerisation |
| Docker Compose | Multi-container orchestration |
| Git and GitHub | Version control |

## Architecture

```mermaid
flowchart TD
    A[Client] --> B[Flask API]
    B --> C[Psycopg]
    C --> D[(PostgreSQL)]
    D --> E[Docker Volume]
```

## Features

- REST API for creating and retrieving notes
- PostgreSQL persistent storage
- Docker Compose orchestration
- Database health checks
- Automatic database table initialisation
- Database connection retries
- Environment-based configuration
- Input validation
- Application health monitoring

## Services

### app

The Flask application handles HTTP requests, validates
incoming data and communicates with PostgreSQL through Psycopg.

The application is accessible at http://localhost:8000.

### db

PostgreSQL stores application records in a named Docker
volume. The database is accessible internally through the
service name `db` on port 5432.

## Prerequisites

- Git
- Docker Desktop or Docker Engine
- Docker Compose
- Available port 8000

## Getting Started

### Clone the repository

```bash
git clone https://github.com/Kelide-Ctrl/devdeploy.git
cd devdeploy
```

### Configure environment variables

Windows PowerShell:

```powershell
Copy-Item .env.example .env
notepad .env
```

Linux:

```bash
cp .env.example .env
nano .env
```

Replace the placeholder password with a strong, unique
password before starting the database.

The .env file is excluded from version control.

### Build and start the application

```bash
docker compose up --build -d
```

### Check running services

```bash
docker compose ps
```

### View application logs

```bash
docker compose logs app
```

### View database logs

```bash
docker compose logs db
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Welcome message |
| GET | /notes | Retrieve stored notes |
| POST | /notes | Create a note |
| GET | /health | Check database connectivity |

## API Examples

### Create a note using PowerShell

```powershell
Invoke-RestMethod -Uri "http://localhost:8000/notes" -Method POST -ContentType "application/json" -Body '{"title":"Learn Docker Compose"}'
```

### Retrieve notes

```powershell
Invoke-RestMethod http://localhost:8000/notes
```

### Check application health

```powershell
Invoke-RestMethod http://localhost:8000/health
```

Expected healthy response:

```json
{
  "database": "connected",
  "status": "ok"
}
```

## Data Persistence

PostgreSQL uses a named Docker volume to preserve records
when containers are removed and recreated.

Create a note, then execute:

```bash
docker compose down
docker compose up --build -d
```

Once both services are ready, retrieve the notes again to
verify that the original records remain available.

Avoid using docker compose down -v unless permanent
database deletion is intended.

## Failure and Recovery Testing

Stop the database:

```bash
docker compose stop db
```

The health endpoint returns HTTP 503 when the database
is unavailable.

Restore the database:

```bash
docker compose start db
```

The health endpoint returns HTTP 200 once connectivity
is restored.

## Manual Test Results

| Test | Result |
|---|---|
| Database connectivity | Passed |
| Note creation | Passed |
| Note retrieval | Passed |
| Data persistence | Passed |
| Invalid input rejection | Passed |
| Database outage detection | Passed |
| Database recovery | Passed |
| Connection retry limit | Passed |
| Internal DNS resolution | Passed |

## Security and Reliability

- Database credentials are excluded from Git.
- SQL queries use parameterised statements.
- PostgreSQL is accessed through the internal Docker network.
- The application port is restricted to localhost.
- Database readiness is monitored through health checks.
- Startup connection attempts are retried up to five times.

## Development Roadmap

- [x] Week 1 - Git and Docker containerisation
- [x] Week 2 - PostgreSQL and Docker Compose
- [ ] Week 3 - Automated testing and GitHub Actions
- [ ] Week 4 - Cloud deployment and monitoring

## Current Limitations

- Flask development server is used for local testing.
- Automated CI/CD is pending.
- Production deployment is pending.

## Internship

Developed during the SkillMe DevOps internship.

[Verified Proof of Work](https://www.skill-me-intern.in/portfolio.html?student_id=3774)

## Author

Emmanuel Odewale

[GitHub](https://github.com/Kelide-Ctrl)