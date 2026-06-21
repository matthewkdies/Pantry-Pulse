from sqlalchemy import Column, DateTime, Float, Integer, String

from app.database import Base


class InventoryItem(Base):
    __tablename__ = "inventory_items"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)  # e.g., "Rice", "Canned Tomatoes"
    category = Column(String(50))  # Optional: "Grains", "Pantry", etc.

    # Core tracking fields
    quantity = Column(Float, default=0.0, nullable=False)
    unit_of_measure = Column(String(20), default="unit")  # "kg", "g", "piece"

    # Critical for kitchen use: Expiry tracking
    expiry_date = Column(DateTime)  # Optional (for food items)
    location = Column(String(100))  # e.g., "Shelf A", "Cupboard B"

    # Future integration hooks
    external_id = Column(String(255), nullable=True)  # For Mealie sync
    last_scanned_date = Column(DateTime, nullable=True)
