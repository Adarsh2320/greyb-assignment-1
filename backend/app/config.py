from pydantic import BaseSettings

class Settings(BaseSettings):
    MILVUS_HOST: str = "localhost"
    MILVUS_PORT: str = "19530"
    EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"

settings = Settings()
