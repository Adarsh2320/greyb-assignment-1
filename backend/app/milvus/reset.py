from pymilvus import connections, utility, Collection
from .schema import create_collection
from .ingest import insert_sample_data


# ----------------------------------------
# 🔥 INDEX CREATION FUNCTION
# ----------------------------------------
def create_index():
    print("📌 Creating index on embedding...")

    collection = Collection("papers")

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

    print("📥 Loading collection into memory...")
    collection.load()
    print("🚀 Collection loaded!")


# ----------------------------------------
# 🔄 RESET + REBUILD COLLECTION
# ----------------------------------------
def reset_collection():
    connections.connect(alias="default", host="localhost", port="19530")

    collection_name = "papers"

    # -------------------------
    # DROP OLD COLLECTION
    # -------------------------
    if utility.has_collection(collection_name):
        print(f"🗑️ Dropping old collection: {collection_name}")
        utility.drop_collection(collection_name)
    else:
        print("⚠️ No existing collection found. Creating fresh one...")

    # -------------------------
    # CREATE NEW SCHEMA
    # -------------------------
    print("📁 Creating new schema...")
    create_collection()  # this returns a collection but no need to store here

    # -------------------------
    # INSERT SAMPLE DATA
    # -------------------------
    print("📝 Inserting sample data...")
    insert_sample_data()

    # -------------------------
    # CREATE INDEX
    # -------------------------
    print("🧱 Building index...")
    create_index()

    print("🎉 Reset Completed Successfully!")


# ----------------------------------------
# Run when executed directly
# ----------------------------------------
if __name__ == "__main__":
    reset_collection()
