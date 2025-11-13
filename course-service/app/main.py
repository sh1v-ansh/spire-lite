from fastapi import FastAPI, status
from fastapi.responses import JSONResponse
import asyncpg
import os
import httpx
from datetime import datetime
from models import HealthResponse, DependencyStatus

app = FastAPI()

async def check_postgres():
    try:
        database_url = os.getenv("DATABASE_URL")
        if not database_url:
            return DependencyStatus(status="unhealthy", error="DATABASE_URL not set")
        
        conn = await asyncpg.connect(database_url)
        await conn.execute("SELECT 1")
        await conn.close()
        return DependencyStatus(status="healthy")
    except Exception as e:
        return {"status": "unhealthy", "error": str(e)}

@app.get("/health", response_model=HealthResponse)
async def health():
    postgres_status = await check_postgres()
    
    overall_status = "healthy"
    if postgres_status["status"] != "healthy":
        overall_status = "unhealthy"
    
    response = HealthResponse(
        service="course-service",
        status=overall_status,
        dependencies={
            "postgres": postgres_status,
        }
    )
    
    status_code = status.HTTP_200_OK if overall_status == "healthy" else status.HTTP_503_SERVICE_UNAVAILABLE
    
    return JSONResponse(
        content=response.model_dump(),
        status_code=status_code
    )
