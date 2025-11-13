from pydantic import BaseModel
from typing import Optional, Dict, Any

class DependencyStatus(BaseModel):
    status: str
    error: Optional[str] = None
    response_time_ms: Optional[int] = None

class HealthResponse(BaseModel):
    service: str
    status: str
    dependencies: Dict[str, DependencyStatus]

