from fastapi import FastAPI

from app.routers.datasets import router as dataset_router

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "Welcome to InsightIQ",
        "status": "Backend is running successfully.",
    }


app.include_router(dataset_router)
