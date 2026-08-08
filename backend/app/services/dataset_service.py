from app.schemas.dataset import CreateDatasetRequest


def create_dataset(request: CreateDatasetRequest):
    return {
        "message": "Backend has been successfully registered.",
        "dataset_name": request.dataset_name,
        "description": request.description,
        "year": request.year,
    }
