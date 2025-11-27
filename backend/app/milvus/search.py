from pymilvus import connections, Collection
from ..services.embedding_service import embed_text

def search_papers(query, top_k=5):
    # Connect to Milvus
    connections.connect(alias="default", host="localhost", port="19530")

    # Load collection
    collection = Collection("papers")
    collection.load()

    # Get query embedding
    query_vec = embed_text(query)

    search_params = {
        "metric_type": "COSINE",
        "params": {"ef": 128}
    }

    results = collection.search(
        data=[query_vec],
        anns_field="embedding",
        param=search_params,
        limit=top_k,
        output_fields=["paper_id", "title", "abstract", "type", "year", "score", "citations"]
    )

    final = []
    for hit in results[0]:
        final.append({
            "paper_id": hit.entity.get("paper_id"),
            "title": hit.entity.get("title"),
            "abstract": hit.entity.get("abstract"),
            "type": hit.entity.get("type"),
            "year": hit.entity.get("year"),
            "score": hit.entity.get("score"),
            "citations": hit.entity.get("citations"),
            "distance": hit.distance
        })

    return final
