from pydantic import BaseModel
from typing import Dict

class Job(BaseModel):
    id: str
    task: str
    payload: Dict
    retries: int = 0