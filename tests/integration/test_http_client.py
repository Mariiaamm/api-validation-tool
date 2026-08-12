from app.infra.http.client import HttpClient
from app.infra.http.methods import HttpMethod
from app.models.test_case import RequestModel


def test_http_client_get_request():
    client = HttpClient()
    request = RequestModel(
        method=HttpMethod.GET,
        environment = "jsonplaceholder",
        endpoint = "/posts/1",
        headers={},
        query_params={},
        body=None,
        timeout=5
    )

    response = client.send(request, "https://jsonplaceholder.typicode.com/posts/1")

    assert response.status_code == 200
    assert response.body["id"] == 1
    assert response.response_time_ms > 0