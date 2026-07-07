from typing import Any
from pydantic import BaseModel, Field

class RequestModel(BaseModel):
    method: str = Field(..., description="HTTP method for the request")
    url: str = Field(..., description="URL for the request")

    headers: dict[str, str] = Field(default_factory=dict, description="Headers for the request")
    query_params: dict[str, str] = Field(default_factory=dict, description="Query for request")
    body: dict[str, Any] | None = None
    timeout: int = Field(default=30, ge=1)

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