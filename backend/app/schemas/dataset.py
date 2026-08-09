from datetime import datetime

from pydantic import BaseModel, ConfigDict


class CreateDatasetRequest(BaseModel):
    dataset_name: str
    description: str | None = None
    year: int


class DatasetResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    dataset_name: str
    description: str | None
    year: int
    created_at: datetime


class UpdateDatasetRequest(BaseModel):
    dataset_name: str
    description: str | None = None
    year: int
