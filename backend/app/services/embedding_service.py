import os
os.environ["TRANSFORMERS_NO_TF"] = "1"
os.environ["TOKENIZERS_PARALLELISM"] = "false"

from sentence_transformers import SentenceTransformer
from functools import lru_cache
from typing import List
import numpy as np


@lru_cache(maxsize=1)
def load_model():
    print("🚀 Loading embedding model (this happens only once)...")
    return SentenceTransformer("all-MiniLM-L6-v2")


def embed_text(text: str):
    model = load_model()
    vector = model.encode(text, convert_to_numpy=True)
    return vector.tolist()


def embed_documents(documents: List[str]) -> list:
    """
    Takes a list of strings and returns a 2D list of embeddings.
    """
    model = load_model()
    embeddings = model.encode(documents, batch_size=32, convert_to_numpy=True)

    # Ensure the shape is always 2D
    embeddings = np.array(embeddings)
    if len(embeddings.shape) == 1:
        embeddings = embeddings.reshape(1, -1)

    return embeddings.tolist()
