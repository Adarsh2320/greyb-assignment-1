from fastapi import APIRouter
from app.milvus.search import search_papers

router = APIRouter()

@router.post("/search")
def search_endpoint(payload: dict):
    query = payload.get("query", "")
    if not query:
        return {"error": "Query is required"}

    results = search_papers(query)
    return {"results": results}
