from pymilvus import (
    FieldSchema, CollectionSchema, DataType, Collection, connections
)

# CONNECT FIRST
connections.connect(
    alias="default",
    host="localhost",
    port="19530"
)


EMBEDDING_DIM = 384  # same as your model

def create_collection():
    fields = [
        FieldSchema(name="paper_id", dtype=DataType.INT64, is_primary=True, auto_id=False),
        FieldSchema(name="title", dtype=DataType.VARCHAR, max_length=300),
        FieldSchema(name="abstract", dtype=DataType.VARCHAR, max_length=3000),
        FieldSchema(name="type", dtype=DataType.VARCHAR, max_length=50),
        FieldSchema(name="year", dtype=DataType.INT64),
        FieldSchema(name="score", dtype=DataType.FLOAT),
        FieldSchema(name="citations", dtype=DataType.INT64),
        FieldSchema(name="cluster_id", dtype=DataType.INT64),
        FieldSchema(name="embedding", dtype=DataType.FLOAT_VECTOR, dim=EMBEDDING_DIM),
    ]

    schema = CollectionSchema(fields, description="Research papers collection")

    try:
        collection = Collection("papers", schema)
        print("📁 Collection 'papers' created!")
    except:
        collection = Collection("papers")
        print("ℹ️ Collection already exists.")

    return collection
