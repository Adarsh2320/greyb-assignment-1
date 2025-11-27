from fastapi import APIRouter
from app.milvus.cluster import run_clustering

router = APIRouter()

@router.post("/run")
def cluster_run(n_clusters: int = 3):
    run_clustering(n_clusters)
    return {"status": "Clustering completed", "clusters": n_clusters}
