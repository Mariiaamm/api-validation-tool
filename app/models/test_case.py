from typing import Any
from pydantic import BaseModel, Field
from app.infra.http.methods import HttpMethod

class RequestModel(BaseModel):
    method: HttpMethod
    environment: str
    endpoint: str

    headers: dict
    query_params: dict
    body: dict[str, Any] | None = None
    timeout: int = Field(default=30, ge=1)

class HttpRequest(BaseModel):
    method: HttpMethod
    url: str
    headers: dict
    query_params: dict
    body: Any
    timeout: int

class ExpectedResponse(BaseModel):
    status_code: int
    headers: dict[str, str] = Field(default_factory=dict, description="Headers for the response")
    json_schema:dict[str, Any] | None = None
    max_response_time_ms: int | None = None

class TestCase(BaseModel):
    id: str
    name: str
    description: str
    request: RequestModel
    expected_response: ExpectedResponse
    tags: list[str] = Field(default_factory=list)