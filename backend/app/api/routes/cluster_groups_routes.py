from fastapi import APIRouter
from app.milvus.client import get_collection

router = APIRouter()

@router.get("/groups")
def get_cluster_groups():
    """
    Returns clusters with papers grouped inside them.
    """
    collection = get_collection()
    collection.load()

    # Fetch cluster_id, title, abstract, year, citations
    results = collection.query(
        expr="cluster_id >= 0",
        output_fields=["paper_id", "title", "abstract", "year", "citations", "cluster_id"],
        limit=2000
    )

    # Group by cluster
    clusters = {}
    for r in results:
        cid = r["cluster_id"]

        if cid not in clusters:
            clusters[cid] = {
                "cluster_id": cid,
                "topic": f"Topic {cid}",    # You can replace this later
                "color": COLORS[cid % len(COLORS)],
                "papers": []
            }

        clusters[cid]["papers"].append({
            "paper_id": r["paper_id"],
            "title": r["title"],
            "abstract": r["abstract"],
            "year": r["year"],
            "citations": r["citations"]
        })

    # return clean list
    return {"clusters": list(clusters.values())}


# Color palette for UI
COLORS = [
    "#FF6B6B",
    "#6BCB77",
    "#4D96FF",
    "#FFC75F",
    "#845EC2",
    "#2C73D2",
]
