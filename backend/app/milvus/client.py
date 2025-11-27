# app/milvus/client.py

from pymilvus import connections, Collection

# Connect once at import
connections.connect(
    alias="default",
    host="localhost",
    port="19530"
)

def get_collection() -> Collection:
    """
    Returns the Milvus collection 'papers'.
    If it does not exist, this will raise an error (as it should).
    """
    return Collection("papers")
