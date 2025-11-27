from app.milvus.schema import create_collection
from app.milvus.ingest import insert_sample_data


def create_index(collection):
    print("📌 Creating index on embedding...")

    collection.create_index(
        field_name="embedding",
        index_params={
            "index_type": "HNSW",
            "metric_type": "COSINE",
            "params": {
                "M": 16,
                "efConstruction": 200
            }
        }
    )

    print("✅ Index created!")


if __name__ == "__main__":
    print("📁 Creating collection...")
    collection = create_collection()

    print("🧱 Building index...")
    create_index(collection)

    print("📝 Inserting sample data...")
    insert_sample_data()

    print("🎉 Milvus setup complete!")
