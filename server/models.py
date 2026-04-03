from pydantic import BaseModel
from typing import List, Optional

class EmailAction(BaseModel):
    action_type: str  # classify / respond
    content: Optional[str] = None

class EmailObservation(BaseModel):
    email_text: str
    step: int
    history: List[str]

class EmailState(BaseModel):
    step_count: int
    done: bool