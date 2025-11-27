from pymilvus import Collection
from app.milvus.client import connect_milvus
from app.milvus.schema import create_collection
from app.services.embedding_service import embed_text
import pandas as pd

def insert_data():
    connect_milvus()
    collection = create_collection()

    df = pd.read_csv("backend/data/abstracts.csv")

    ids = []
    titles = []
    abstracts = []
    types = []
    years = []
    scores = []
    embeddings = []

    for _, row in df.iterrows():
        emb = embed_text(row["abstract"])  # your model

        ids.append(int(row["id"]))
        titles.append(row["title"] if "title" in row else "Untitled")
        abstracts.append(row["abstract"])
        types.append(row["type"] if "type" in row else "research")
        years.append(int(row["year"] if "year" in row else 0))
        scores.append(float(row["citations"] if "citations" in row else 0))
        embeddings.append(emb)

    print("Inserting data into Milvus...")

    collection.insert([
        ids,
        titles,
        abstracts,
        types,
        years,
        scores,
        embeddings
    ])

    collection.flush()
    print("🎉 Insert completed successfully!")
