# to do list models

from pydantic import BaseModel
from typing import Optional

class Tasks(BaseModel):
    id: Optional[int] = None
    name: str
    status: bool