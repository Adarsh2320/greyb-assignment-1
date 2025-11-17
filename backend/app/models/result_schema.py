from pydantic import BaseModel
from typing import List, Dict, Optional

class DocumentResult(BaseModel):
    id: str
    title: str
    abstract: str
    type: str
    pub_year: int
    citation_count: Optional[int]
    score: float

class ClusterInfo(BaseModel):
    cluster_id: int
    keywords: List[str]
    doc_ids: List[str]
    year_counts: Dict[str, int]

class SearchResponse(BaseModel):
    query: str
    results: List[DocumentResult]
    clusters: List[ClusterInfo]
