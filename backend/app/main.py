from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "Welcome to InsightIQ",
        "status": "Backend is running successfully.",
    }
