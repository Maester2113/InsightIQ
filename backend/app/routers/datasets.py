from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.schemas.dataset import (
    CreateDatasetRequest,
    DatasetResponse,
    UpdateDatasetRequest,
)
from app.services.dataset_service import (
    create_dataset,
    get_datasets,
    get_dataset,
    update_dataset,
    delete_dataset,
)

router = APIRouter()


@router.post("/dataset", response_model=DatasetResponse)
def create_dataset_endpoint(
    request: CreateDatasetRequest,
    db: Session = Depends(get_db),
):
    return create_dataset(db, request)


@router.get("/dataset", response_model=list[DatasetResponse])
def get_datasets_endpoint(
    db: Session = Depends(get_db),
):
    return get_datasets(db)


@router.get("/dataset/{dataset_id}", response_model=DatasetResponse)
def get_dataset_endpoint(
    dataset_id: int,
    db: Session = Depends(get_db),
):
    dataset = get_dataset(db, dataset_id)

    if dataset is None:
        raise HTTPException(
            status_code=404,
            detail="Dataset not found",
        )

    return dataset


@router.put("/dataset/{dataset_id}", response_model=DatasetResponse)
def update_dataset_endpoint(
    dataset_id: int,
    request: UpdateDatasetRequest,
    db: Session = Depends(get_db),
):
    dataset = update_dataset(db, dataset_id, request)

    if dataset is None:
        raise HTTPException(
            status_code=404,
            detail="Dataset not found",
        )

    return dataset


@router.delete("/dataset/{dataset_id}")
def delete_dataset_endpoint(
    dataset_id: int,
    db: Session = Depends(get_db),
):
    deleted = delete_dataset(db, dataset_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Dataset not found",
        )

    return {"message": "Dataset deleted successfully"}
