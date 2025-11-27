from pymilvus import connections, Collection
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.cluster import KMeans
import numpy as np

# Predefined colors for up to 10 clusters
CLUSTER_COLORS = [
    "#3b82f6", "#10b981", "#f59e0b", "#ef4444", "#8b5cf6",
    "#06b6d4", "#84cc16", "#ec4899", "#a855f7", "#f97316"
]

def generate_cluster_topic(papers):
    texts = [p["abstract"] for p in papers if "abstract" in p]

    if len(texts) == 0:
        return "General"

    vectorizer = TfidfVectorizer(stop_words="english", max_features=20)
    vecs = vectorizer.fit_transform(texts)

    terms = vectorizer.get_feature_names_out()
    return " ".join(terms[:3]).title()


def get_cluster_groups():
    connections.connect(alias="default", host="localhost", port="19530")

    collection = Collection("papers")
    collection.load()

    print("📥 Fetching papers with cluster IDs...")

    results = collection.query(
        expr="cluster_id >= 0",
        output_fields=[
            "paper_id",
            "title",
            "authors",
            "abstract",
            "year",
            "citations",
            "topics",
            "summary",
            "cluster_id"
        ],
        limit=20000
    )

    # --------------------
    # GROUP BY CLUSTER
    # --------------------
    clusters = {}
    for item in results:
        cid = item["cluster_id"]
        if cid not in clusters:
            clusters[cid] = []
        clusters[cid].append(item)

    # --------------------
    # BUILD RESPONSE
    # --------------------
    response = {"clusters": []}

    for cid, papers in clusters.items():
        color = CLUSTER_COLORS[cid % len(CLUSTER_COLORS)]
        topic = generate_cluster_topic(papers)

        response["clusters"].append({
            "cluster_id": cid,
            "color": color,
            "topic": topic,
            "papers": papers
        })

    print("📦 Cluster groups prepared!")
    return response
