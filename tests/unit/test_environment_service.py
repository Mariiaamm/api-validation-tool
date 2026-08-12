from app.application.services.environment_service import EnvironmentService
import pytest

def test_build_url():
    service = EnvironmentService()

    url = service.build_url(
        "jsonplaceholder",
        "/posts/1"
    )

    assert url == (
        "https://jsonplaceholder.typicode.com/posts/1"
    )

def test_unknown_environment():
    service = EnvironmentService()

    with pytest.raises(ValueError):
        service.get_environment("unknown")
        

