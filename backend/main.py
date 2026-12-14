from backend.routers import products
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="ShopSense AI",
    description="Agentic Multimodal Personal Shopping Assistant",
    version="0.1.0"
)

# Allowed frontend origins
origins = [
    "http://localhost:4200",
    "http://127.0.0.1:4200"
]

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:4200",
        "http://127.0.0.1:4200"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

# Register product routes
app.include_router(products.router)

@app.get("/")
def home():
    return {
        "application": "ShopSense AI",
        "message": "Welcome to ShopSense AI",
        "status": "running"
    }


@app.get("/api/health")
def health_check():
    return {
        "status": "healthy",
        "version": "0.1.0"
    }