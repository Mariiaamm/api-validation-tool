from typing import Any

import requests

from app.models.test_case import RequestModel
from app.models.test_result import ResponseModel

class HttpClient:
    def send(self, request: RequestModel) -> ResponseModel:
        response = requests.request(
            method=request.method.value,
            url=request.url,
            headers=request.headers,
            params=request.query_params,
            json=request.body,
            timeout=request.timeout
        )

        return ResponseModel(
            status_code=response.status_code,
            headers=dict(response.headers),
            body=self._parse_body(response),
            response_time_ms=int(response.elapsed.total_seconds() * 1000),
            )
    
    @staticmethod
    def _parse_body(response: requests.Response) -> Any:
        try: 
            return response.json()
        except ValueError:
            return response.text
        



