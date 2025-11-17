from pydantic import BaseModel
from typing import Optional

class FilterRequest(BaseModel):
    type: Optional[str] = None
    year: Optional[int] = None
    score: Optional[float] = None
    max_score: Optional[float] = None
