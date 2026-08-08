from fastapi import APIRouter

from app.schemas.dataset import CreateDatasetRequest, DatasetResponse
from app.services.dataset_service import create_dataset

router = APIRouter()
# This is not app = FastAPI() because app refers to the entire FastAPI applications
# whereas router represents a group of related endpoints ie dataset related endpoints.


@router.post("/dataset", response_model=DatasetResponse)
def create_dataset_endpoint(request: CreateDatasetRequest):
    return create_dataset(request)
