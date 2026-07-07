from app.infra.http.client import HttpClient
from app.models.test_case import RequestModel
from app.infra.http.methods import HttpMethod

request = RequestModel(
    method = HttpMethod.GET,
    url="https://jsonplaceholder.typicode.com/posts/1"
)

client = HttpClient()
response = client.send(request)

print(response)
