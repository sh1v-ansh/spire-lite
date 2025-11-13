# SPIRE-lite

## Description

SPIRE-lite is a microservices-based course registration and planning system, that is designed to a faster and more intuitive version of SPIRE. It has comes with features for user management, a course catalog, and academic planning.

It enables students to:
- Create and manage user accounts with authentication
- Browse and enroll in courses with real time seat availability
- Plan their academic schedule with prerequisite validation

## Architecture Overview

- User Service: Handles user CRUD operations, profile management, and authentication using JWT tokens
- Course Service: Manages the course catalog, enroll/drop, and provides real-time seat updates. Depends on user-service for authentication
- Planner Service: Validates course prerequisites, makes course schedules, and performs academic planning checks. Depends on both user-service and course-service

Infrastructure:
- PostgreSQL: Relational database service with separate database instance for each service
- Redis: Caching layer for the planner service
- Nginx: API gateway:
  - `/users/*` → user-service
  - `/courses/*` → course-service
  - `/planner/*` → planner-service

Services communicate over a Docker network called (`spire-network`) and implement health checks that verify that the services and their dependencies are functional.

## Prerequisites

- Docker (version 20.10 or higher)
- Docker Compose (version 2.0 or higher)
- Python 3.11+ 
- Git

To verify your Docker installation:
```bash
docker --version
docker-compose --version
```

## Installation and setup

1. Clone the repo:
   ```bash
   git clone https://github.com/sh1v-ansh/spire-lite
   cd spire-lite
   ```

2. Set environment variables:
   Create a `.env` file in the root directory to customize JWT secret:
   ```bash
   JWT_SECRET_KEY=yourkeyhere
   ```

3. Build and start all services:
   ```bash
   docker-compose up --build
   ```
   
   This command will:
   - Build Docker images for all three services
   - Start PostgreSQL and initialize databases
   - Start Redis
   - Start all microservices
   - Start Nginx API gateway

4. Verify services are running:
   ```bash
   docker-compose ps
   ```
   
   All services should show as "Up" and healthy.

5. Check logs (if needed):
   ```bash
   docker-compose logs -f
   ```

## Usage instructions

### Health Check Endpoints

```
# USer service health
curl http://localhost/users/health

# Course service health
curl http://localhost/courses/health

# Planner service health
curl http://localhost/planner/health
```

**Nginx gateway health:**
```bash
curl http://localhost/health
```

## API documentation

### User Service Health

Endpoint: `GET /users/health` or `GET http://localhost:8001/health`

### Course Service Health

Endpoint: `GET /courses/health` or `GET http://localhost:8002/health`

### Planner Service Health

Endpoint: `GET /planner/health` or `GET http://localhost:8003/health`

### Nginx Gateway Health

Endpoint: `GET /health`

## Testing

1. **Start all services:**
   ```bash
   docker-compose up -d
   ```

2. **Test health endpoints:**
   ```bash
   # Test user service
   curl http://localhost/users/health
   
   # Test course service
   curl http://localhost/courses/health
   
   # Test planner service
   curl http://localhost/planner/health
   
   # Test nginx gateway
   curl http://localhost/health
   ```


## Project Structure

```
spire-lite/
├── ARCHITECTURE.md              # Architecture documentation
├── CODE_PROVENANCE.md           # Code provenance
├── README.md                    # This file
├── architecture-diagram.png     # System architecture diagram
├── docker-compose.yml           # Docker Compose config
├── nginx/
│   └── nginx.conf               # Nginx API gateway config
├── user-service/
│   ├── app/
│   │   ├── main.py              # User service FastAPI app
│   │   └── models.py            # User service data models
│   ├── Dockerfile               # User service Docker image
│   └── requirements.txt         # Python dependencies
├── course-service/
│   ├── app/
│   │   ├── main.py              # Course service FastAPI app
│   │   └── models.py            # Course service data models
│   ├── Dockerfile               # Course service Docker image
│   └── requirements.txt         # Python dependencies
├── planner-service/
│   ├── app/
│   │   ├── main.py              # Planner service FastAPI app
│   │   └── models.py            # Planner service data models
│   ├── Dockerfile               # Planner service Docker image
│   └── requirements.txt         # Python dependencies
└── tests/                       # Tests (TO-DO)
```
