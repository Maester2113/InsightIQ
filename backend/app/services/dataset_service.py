from sqlalchemy.orm import Session

from app.models.dataset import Dataset
from app.schemas.dataset import (
    CreateDatasetRequest,
    UpdateDatasetRequest,
)


def create_dataset(
    db: Session,
    request: CreateDatasetRequest,
) -> Dataset:
    dataset = Dataset(
        dataset_name=request.dataset_name,
        description=request.description,
        year=request.year,
    )

    db.add(dataset)
    db.commit()
    db.refresh(dataset)

    return dataset


def get_datasets(db: Session) -> list[Dataset]:
    return db.query(Dataset).all()


def get_dataset(
    db: Session,
    dataset_id: int,
) -> Dataset | None:
    return db.query(Dataset).filter(Dataset.id == dataset_id).first()


def update_dataset(
    db: Session,
    dataset_id: int,
    request: UpdateDatasetRequest,
) -> Dataset | None:
    dataset = db.query(Dataset).filter(Dataset.id == dataset_id).first()

    if dataset is None:
        return None

    dataset.dataset_name = request.dataset_name
    dataset.description = request.description
    dataset.year = request.year

    db.commit()
    db.refresh(dataset)

    return dataset


def delete_dataset(
    db: Session,
    dataset_id: int,
) -> bool:
    dataset = db.query(Dataset).filter(Dataset.id == dataset_id).first()

    if dataset is None:
        return False

    db.delete(dataset)
    db.commit()

    return True
