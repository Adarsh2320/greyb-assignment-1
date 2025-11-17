from pydantic import BaseModel
from typing import Optional

class SearchRequest(BaseModel):
    query: str
    doc_type: str = "both"  # "patent", "paper", or "both"
    date_from: Optional[int] = None
    date_to: Optional[int] = None
    top_k: int = 50
