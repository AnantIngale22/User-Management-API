from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
import os

from db import database, metadata, engine
import auth
import customers


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager for database connections."""
    await database.connect()
    yield
    await database.disconnect()


app = FastAPI(
    title="User Management API",
    description="A comprehensive user management system with authentication and authorization",
    version="1.0.0",
    lifespan=lifespan
)

# Health check endpoint
@app.get("/", tags=["Health"])
def health_check():
    """Health check endpoint."""
    return {"status": "healthy", "message": "User Management API is running"}

# Static files for uploads
uploads_dir = "uploads"
os.makedirs(uploads_dir, exist_ok=True)
app.mount("/static", StaticFiles(directory=uploads_dir), name="static")

# Include routers
app.include_router(auth.router)
app.include_router(customers.router)

# Create database tables
metadata.create_all(engine)