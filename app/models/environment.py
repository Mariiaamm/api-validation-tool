from pydantic import BaseModel

class Environment(BaseModel):
    name: str
    base_url: str