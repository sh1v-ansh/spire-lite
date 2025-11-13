## System Purpose

This application is meant to be a new and improved version of SPIRE, albeit smaller. A lot of people, myself included, find SPIRE to be quite slow and unintuitive. That is why I am building a faster and more efficient version of SPIRE that is intuitive and nice to use. It has real user potential.

## Service Boundaries

The scope of this application is narrowed to 3 services:

- User Service - This service handles user CRUD operations for users (creation, deletion, updating profile data) and authentication.

- Course Service - This service retrieves the course catalog, and allows the user to enroll/drop the course. Provides real time updates on the seats. Depends on user service since user needs to be signed up in order to view, select courses and verify prereqs.

- Planner Service - This service is responsible for performing checks on the user to see what courses they can validly take. Also
returns the schedule of the user. This is tentative but I'm thinking of having it construct and store a Directed Acyclic Graph
to represent course schedules and validate that prereqs have been satisfied. (Depends on course service and user service)

## Data Flow

- User Service - health check request sent to the /health endpoint, return ok if healthy

- Course Service - health check request sent to the /health endpoint, returns ok if healthy

- Planner Service - health check request sent to the /health endpoint, returns ok if healthy

Each follows this response pattern:

{
  "service": "service-name",
  "status": "healthy",
  "dependencies": {
    "dependent-service": {
      "status": "healthy",
      "response_time_ms": 15
    }
  }
}

## Communication Patterns

- User service returns healthy if its up and postgreSQL is up. Also 
- Course service returns healthy if its up and postgreSQL is up.
- Planner service returns healthy if its up, postgreSQL is up and redis is up. Uses bounded retries.

## Tech Stack

- FastAPI + Uvicorn for all services. Quick to build, async I/O.
- Redis for request caching. Fast storage.
- Nginx for API gateway. Simple path based routing.
- Docker Compose for coordinating the microservices. Works excellently with Docker.
- PyJWT for Auth. 
- Pydantic for model validation
- PostgreSQL for relational database
- Pytest for testing
