"""Main FastAPI application."""
from contextlib import asynccontextmanager
from fastapi import FastAPI
from pathlib import Path

from app.api.v1.api import api_router
from app.services.data_service import data_service


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Handle application startup and shutdown events."""
    # Startup: Load CSV data into memory
    csv_path = Path(__file__).parent / "bank_branches.csv"

    if not csv_path.exists():
        raise FileNotFoundError(f"CSV file not found at {csv_path}")

    data_service.load_data(str(csv_path))
    print("Application startup complete.")

    yield

    # Shutdown
    print("Application shutdown complete.")


# Create FastAPI application
app = FastAPI(
    title="Bank Branches API",
    description="A REST API for querying bank branch information",
    version="1.0.0",
    lifespan=lifespan
)

# Include API router
app.include_router(api_router, prefix="/api/v1")


@app.get("/")
async def root():
    """Root endpoint providing basic API information."""
    return {
        "message": "Bank Branches API",
        "version": "1.0.0",
        "docs": "/docs",
        "redoc": "/redoc"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=6419,
        workers=1,
    )
