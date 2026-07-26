from typing import Any

import requests

from app.models.test_case import RequestModel
from app.models.test_result import ResponseModel

from app.core.logging.logging import get_logger

from app.core.exceptions.http_exceptions import HttpRequestError, ResponseParsingError

logger = get_logger(__name__)

class HttpClient:
    def send(self, request: RequestModel) -> ResponseModel:

        logger.info(
            f"Sending HTTP request: "
            f"{request.method.value} {request.url}"
        )

        try:
            response = requests.request(
                method=request.method.value,
                url=request.url,
                headers=request.headers,
                params=request.query_params,
                json=request.body,
                timeout=request.timeout
            )

        except requests.RequestException as error:

            logger.error(
                f"HTTP request failed: "
                f"{request.method.value} {request.url}"
            )

            raise HttpRequestError(
                message=str(error),
                url=request.url
            )

        response_time_ms = int(
            response.elapsed.total_seconds() * 1000
        )

        logger.info(
            f"Received HTTP response: "
            f"status={response.status_code}, "
            f"time={response_time_ms}ms"
        )


        return ResponseModel(
            status_code=response.status_code,
            headers=dict(response.headers),
            body=self._parse_body(response),
            response_time_ms=response_time_ms,
        )

    
    @staticmethod
    def _parse_body(response: requests.Response) -> Any:
        try:
            return response.json()

        except ValueError:
            logger.debug(
                "Response body is not JSON, returning text"
            )

            return response.text
        



