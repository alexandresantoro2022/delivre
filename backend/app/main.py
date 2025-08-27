from fastapi import FastAPI

app = FastAPI(title="Delivre App API", version="0.1.0")

@app.get("/")
def read_root():
    """A simple root endpoint to confirm the API is running."""
    return {"message": "Welcome to the Delivre App API!"}

from app.api.endpoints import auth as auth_router

app.include_router(auth_router.router, prefix="/api/v1/auth", tags=["Authentication"])
