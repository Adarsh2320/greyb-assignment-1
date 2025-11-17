from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .models.request_schema import SearchRequest
from .models.result_schema import SearchResponse, DocumentResult, ClusterInfo
from .models.filter_schema import FilterRequest


from .services.embedding_service import embed_text
from .db.faiss_fallback import faiss_engine


app = FastAPI(title="Semantic Search Platform API 🚀")


# -------------------------
#  CORS CONFIG (FOR FRONTEND)
# -------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],    # In production restrict this
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# -------------------------
#  ROUTES
# -------------------------

@app.get("/")
def root():
    return {"message": "Backend is running 🚀"}


@app.post("/search", response_model=SearchResponse)
def search(req: SearchRequest):
    

    # Load or build FAISS index only when needed
    faiss_engine.load_or_build()

    # Embed user query
    query_embedding = embed_text(req.query)

    # Run semantic search
    indices, distances = faiss_engine.search(query_embedding, req.top_k)

    results = []
    df = faiss_engine.data

    for idx, dist in zip(indices, distances):
        row = df.iloc[idx]

        results.append(
            DocumentResult(
                id=str(row.get("id", idx)),
                title=row.get("title", "Untitled"),
                abstract=row.get("abstract", "No abstract provided"),
                type=row.get("type", "Unknown"),
                pub_year=int(row.get("year", 0)),
                citation_count=row.get("citations", None),
                score=round(float(dist), 4)
            )
        )

    # Dummy cluster (will replace later)
    dummy_cluster = ClusterInfo(
        cluster_id=0,
        keywords=["semantic", "retrieval", "AI"],
        doc_ids=[r.id for r in results],
        year_counts={}
    )

    return SearchResponse(
        query=req.query,
        results=results,
        clusters=[dummy_cluster]
    )


@app.post("/embed")
def embed_debug(req: SearchRequest):
    """ Debug endpoint to verify embeddings are generated correctly """

    vector = embed_text(req.query)

    return {
        "query": req.query,
        "vector_length": len(vector),
        "vector_preview": vector[:5]
    }
    
@app.post("/filter", response_model=SearchResponse)
def filter_papers(filters: FilterRequest):

    # Ensure FAISS data is loaded (we are not running a vector search here)
    faiss_engine.load_or_build()
    df = faiss_engine.data.copy()

    # -------------------------
    # APPLY FILTERS
    # -------------------------
    if filters.type and "type" in df.columns:
         df = df[df["type"].fillna("").str.lower() == filters.type.lower()]


    if filters.year and "year" in df.columns:
        df = df[df["year"] == filters.year]

    if filters.score :
        df = df[df["score"] >= filters.score]

    if filters.max_score is not None:
        df = df[df["score"] <= filters.max_score]

    # -------------------------
    # Build results list
    # -------------------------
    results = []
    for _, row in df.iterrows():
        results.append(
            DocumentResult(
                id=str(row.get("id")),
                title=row.get("title", "Untitled"),
                abstract=row.get("abstract", "No abstract provided"),
                type=row.get("type", "Unknown"),
                pub_year=int(row.get("year", 0)),
                citation_count=row.get("citations"),
                score=float(row.get("score", 0.0)),
            )
        )

    # Dummy cluster for now
    dummy_cluster = ClusterInfo(
        cluster_id=0,
        keywords=["filter", "results"],
        doc_ids=[r.id for r in results],
        year_counts={},
    )

    return SearchResponse(
        query="filters applied",
        results=results,
        clusters=[dummy_cluster],
    )

