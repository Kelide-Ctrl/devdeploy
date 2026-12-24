\# DevDeploy



DevDeploy is a containerised notes API built with Python,

Flask and Docker as part of my DevOps internship at SkillMe.



The project follows a four-week development roadmap covering

containerisation, database integration, continuous integration

and automated cloud deployment.



\## Week 1 — Git and Docker



The first phase focuses on building a lightweight web application,

managing source code with Git and creating a reproducible

Docker environment.



\## Features



\- Flask web application

\- JSON-based notes API

\- Application health endpoint

\- Docker containerisation

\- Dependency management

\- Git version control

\- Container logging



\## Technology Stack



| Technology | Purpose |

|---|---|

| Python 3.12 | Container runtime |

| Flask | Web framework |

| Docker | Containerisation |

| Git | Version control |

| GitHub | Source code hosting |

| Linux | Container environment |



\## Project Structure



\- `app.py` — Flask application and API endpoints

\- `requirements.txt` — Python dependencies

\- `Dockerfile` — Docker image instructions

\- `.dockerignore` — Docker build exclusions

\- `.gitignore` — Git exclusions

\- `README.md` — Project documentation



\## Prerequisites



\- Git

\- Docker Desktop or Docker Engine

\- Available port 8000



\## Installation and Execution



After cloning the repository, navigate into the project directory.



\### Build the Docker image



```bash

docker build -t devdeploy .

```



\### Run the container



```bash

docker run -d --name devdeploy-app -p 127.0.0.1:8000:8000 devdeploy

```



\### Verify the container



```bash

docker ps

```



\### View application logs



```bash

docker logs devdeploy-app

```



\### Monitor logs in real time



```bash

docker logs -f devdeploy-app

```



\## API Endpoints



| Method | Endpoint | Description |

|---|---|---|

| GET | / | Welcome message |

| GET | /notes | Retrieve notes |

| GET | /health | Check application availability |



\### Application URLs



\- http://localhost:8000/

\- http://localhost:8000/notes

\- http://localhost:8000/health



\### Sample Health Response



```json

{

&#x20; "status": "ok"

}

```



\## Container Management



\### Stop the container



```bash

docker stop devdeploy-app

```



\### Restart the stopped container



```bash

docker start devdeploy-app

```



\### Remove the stopped container



```bash

docker rm devdeploy-app

```



\## Technical Decisions



\- Used a slim Python base image to reduce image size.

\- Separated dependency installation from application code

&#x20; to improve Docker layer caching.

\- Used a .dockerignore file to exclude unnecessary files.

\- Restricted published port access to localhost.

\- Implemented a health endpoint for application monitoring.



\## Current Limitations



\- Notes are stored in memory.

\- The application uses Flask's development server.

\- Automated testing and deployment are pending.



\## Development Roadmap



\- \[x] Week 1 — Git and Docker containerisation

\- \[ ] Week 2 — Database integration with Docker Compose

\- \[ ] Week 3 — Automated testing and GitHub Actions

\- \[ ] Week 4 — Cloud deployment and health monitoring



\## Author



Emmanuel Odewale



DevOps Intern | SkillMe

