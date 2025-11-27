from pymilvus import connections, Collection
import numpy as np
from sklearn.cluster import KMeans

def run_clustering(n_clusters=3):
    print("🔗 Connecting to Milvus...")
    connections.connect(alias="default", host="localhost", port="19530")

    collection = Collection("papers")
    collection.load()

    print("📥 Fetching all embeddings...")

    SAFE_LIMIT = 16384
    total = collection.num_entities
    limit = min(total, SAFE_LIMIT)

    results = collection.query(
        expr="paper_id >= 0",
        output_fields=[
            "paper_id", "title", "abstract", "type",
            "year", "score", "citations",
            "cluster_id", "embedding"
        ],
        limit=limit
    )

    if len(results) == 0:
        print("❌ No records found!")
        return {"message": "No records found"}

    embeddings = [r["embedding"] for r in results]
    paper_ids = [r["paper_id"] for r in results]

    X = np.array(embeddings)

    print(f"📊 Running KMeans on {len(X)} vectors...")
    kmeans = KMeans(n_clusters=n_clusters, random_state=42)
    labels = kmeans.fit_predict(X)

    print("💾 Updating cluster_id in Milvus...")

    full_rows = [
        [
            r["paper_id"],
            r["title"],
            r["abstract"],
            r["type"],
            r["year"],
            r["score"],
            r["citations"],
            int(label),     # <-- NEW CLUSTER ID
            r["embedding"]
        ]
        for r, label in zip(results, labels)
    ]

    # Convert row-wise → column-wise (Milvus format)
    columns = list(zip(*full_rows))
    columns = [list(col) for col in columns]

    # Upsert all rows at once
    collection.upsert(columns)

    collection.flush()

    print("🎉 Clustering complete!")
    return {"message": "Clustering done!", "clusters": int(n_clusters)}
