from app.models.environment import Environment

class EnvironmentService: 
    def __init__(self):
        self.environments = {
            "jsonplaceholder": Environment(
                name = "jsonplaceholder",
                base_url = "https://jsonplaceholder.typicode.com"
            )
        }

    def get_environment(self, name: str) -> Environment:
        if name not in self.environments:
            raise ValueError(
                f"Environment '{name}' not found"
            )
        return self.environments[name]

    def build_url(self, environment_name: str, endpoint: str) -> str:
        environment = self.get_environment(environment_name)
        return (
            f"{environment.base_url}"
            f"{endpoint}"
        )
