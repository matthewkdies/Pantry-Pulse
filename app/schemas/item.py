from datetime import datetime

from pydantic import BaseModel, Field


class ItemCreate(BaseModel):
    name: str = Field(
        ..., min_length=1, description="Item name (e.g., 'Whole Wheat Flour')"
    )
    category: str = Field(
        None, max_length=50, description="Category like 'Grains' or 'Pantry'"
    )
    quantity: float = Field(..., ge=0.0)
    unit_of_measure: str = Field("unit", min_length=1, max_length=20)  # e.g., "kg"

    # Optional fields for pantry items
    expiry_date: datetime | None = None
    location: str = Field(None, min_length=3, max_length=100)

    class Config:
        from_attributes = True


class ItemUpdate(ItemCreate):
    quantity: float | None = None
    expiry_date: datetime | None = None


class ItemResponse(ItemCreate):
    id: int
    last_scanned_date: datetime | None
    external_id: str | None  # Will be populated by integrations later

    class Config:
        from_attributes = True
