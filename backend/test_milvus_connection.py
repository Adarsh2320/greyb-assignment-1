from pymilvus import connections

try:
    connections.connect(alias="default", host="127.0.0.1", port="19530")
    print("Milvus connection successful!")
except Exception as e:
    print("Milvus connection failed:", e)
