from fastapi import APIRouter
from app.models.filter_schema import FilterRequest
from app.models.result_schema import SearchResponse, DocumentResult, ClusterInfo
from app.milvus.client import get_collection

router = APIRouter()

@router.post("/filter", response_model=SearchResponse)
def filter_endpoint(filters: FilterRequest):
    collection = get_collection()

    expr_parts = []

    if filters.type:
        expr_parts.append(f'type == "{filters.type}"')

    if filters.year:
        expr_parts.append(f'year == {filters.year}')

    if filters.score:
        expr_parts.append(f'score >= {filters.score}')

    if filters.max_score is not None:
        expr_parts.append(f'score <= {filters.max_score}')

    # Combine filter conditions
    expr = " and ".join(expr_parts) if expr_parts else ""

    # Load collection
    collection.load()

    # Perform Milvus query
    results = collection.query(
        expr=expr,
        output_fields=[
            "paper_id", "title", "abstract",
            "type", "year", "citations", "score"
        ],
        limit=50
    )

    # Convert to response objects
    response_docs = [
        DocumentResult(
            id=str(r["paper_id"]),
            title=r["title"],
            abstract=r["abstract"],
            type=r["type"],
            year=r["year"],
            citations=r["citations"],
            score=r["score"]
        )
        for r in results
    ]

    dummy_cluster = ClusterInfo(
        cluster_id=0,
        keywords=["filtered"],
        doc_ids=[d.id for d in response_docs],
        year_counts={}
    )

    return SearchResponse(
        query="filters applied",
        results=response_docs,
        clusters=[dummy_cluster]
    )
