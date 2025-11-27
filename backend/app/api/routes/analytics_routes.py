# app/api/routes/analytics_routes.py

from fastapi import APIRouter
from collections import Counter
from app.milvus.client import get_collection

router = APIRouter()

@router.get("/analytics")
async def analytics():
    collection = get_collection()

    data = collection.query(
        expr="", 
        output_fields=["type", "year"]
    )

    year_counts = Counter([d["year"] for d in data])
    type_counts = Counter([d["type"] for d in data])

    return {
        "total_papers": len(data),
        "year_counts": dict(year_counts),
        "type_counts": dict(type_counts),
        "cluster_distribution": {
            "cluster_0": len(data)
        }
    }
