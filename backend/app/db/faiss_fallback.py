import os
import numpy as np
import pandas as pd
import faiss
from typing import Tuple

from ..services.embedding_service import embed_documents


class FAISSIndexEngine:
    def __init__(self):
        self.index_path = "backend/data/faiss_index.bin"
        self.data_path = "backend/data/abstracts.csv"
        self.dimension = 384  # embedding size from model
        self.index = None
        self.data = None   # loaded dataframe


    def load_or_build(self):
        """Load index if available, otherwise build a new one"""

        # Load data first
        if self.data is None:
            if not os.path.exists(self.data_path):
                raise FileNotFoundError(
                    f"Dataset not found at {self.data_path}. Please place abstracts.csv."
                )
            print("📄 Loading dataset...")
            self.data = pd.read_csv(self.data_path).fillna("")

        # If index exists, load it
        if os.path.exists(self.index_path):
            print("📁 Loading existing FAISS index...")
            self.index = faiss.read_index(self.index_path)
            return

        print("⚙️ No index found — building new one...")
        print("🔍 Generating embeddings (this may take a minute)...")

                # Ensure dataset contains 'abstract' column
        if "abstract" not in self.data.columns:
            raise ValueError("Dataset missing required column: 'abstract'")

        # Extract only non-empty abstracts
        documents = [str(x).strip() for x in self.data["abstract"] if str(x).strip()]

        if len(documents) == 0:
            raise ValueError("Dataset contains no valid abstracts to embed.")

        print(f"📚 Total valid documents: {len(documents)}")

        # Generate embeddings
        embeddings = embed_documents(documents)


        # Convert to float32 (required by FAISS)
        embeddings = np.array(embeddings).astype("float32")

        # Create index
        self.index = faiss.IndexFlatL2(self.dimension)
        self.index.add(embeddings)

        # Save for future fast load
        faiss.write_index(self.index, self.index_path)
        print(f"✅ FAISS Index saved -> {self.index_path}")


    def search(self, query_embedding, top_k=5) -> Tuple[list, list]:
        """Perform similarity search"""

        query_vector = np.array([query_embedding]).astype("float32")
        distances, indices = self.index.search(query_vector, top_k)

        return indices[0], distances[0]


# Singleton instance
faiss_engine = FAISSIndexEngine()
