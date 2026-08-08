from pydantic import BaseModel, Field


class CreateDatasetRequest(BaseModel):
    dataset_name: str = Field(
        min_length=1, max_length=100, description="Enter the name of the dataset."
    )
    description: str | None
    year: int = Field(
        ge=1800, le=2026, description="Enter the year when the dataset was published."
    )


class DatasetResponse(BaseModel):
    dataset_name: str
    description: str | None
    year: int
    message: str
