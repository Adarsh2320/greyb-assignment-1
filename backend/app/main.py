from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import search_routes, filter_routes, analytics_routes, cluster_routes, cluster_groups_routes

app = FastAPI(title="Semantic Search Platform API 🚀")

# -----------------------------------
# 🚀 CORS (Frontend Communication)
# -----------------------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],         
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -----------------------------------
# 🏁 Root
# -----------------------------------
@app.get("/")
def root():
    return {"message": "Backend is running 🚀"}

# Include routes
app.include_router(search_routes.router, prefix="/api")
app.include_router(filter_routes.router, prefix="/api")
app.include_router(analytics_routes.router, prefix="/api")
app.include_router(cluster_routes.router, prefix="/api/cluster")
app.include_router(cluster_groups_routes.router, prefix="/api/cluster")


