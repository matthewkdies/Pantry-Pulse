from typing import Dict, List, Optional

from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.item import InventoryItem
from app.schemas.item import ItemCreate, ItemResponse, ItemUpdate


class InventoryService:
    @staticmethod
    def add_item(db: Session, item_data: ItemCreate) -> ItemResponse:
        # Convert to ORM instance (handle unit conversion if needed)
        db_item = InventoryItem(
            name=item_data.name,
            quantity=item_data.quantity,
            unit_of_measure=item_data.unit_of_measure,
            category=item_data.category or "Pantry",
            location=item_data.location,
        )

        # Add expiry logic: If date provided, calculate from now (optional)
        if item_data.expiry_date:
            db_item.expiry_date = item_data.expiry_date

        db.add(db_item)
        db.commit()
        db.refresh(db_item)

        return ItemResponse.from_orm(db_item)

    @staticmethod
    def update_item(db: Session, item_id: int, update_data: ItemUpdate) -> ItemResponse:
        db_item = db.query(InventoryItem).filter(InventoryItem.id == item_id).first()

        if not db_item:
            raise ValueError("Item not found")

        # Update fields - skip non-provided values
        for field in ["quantity", "expiry_date", "location"]:
            value = getattr(update_data, field)
            if value is not None:
                setattr(db_item, field, value)

        db.commit()
        db.refresh(db_item)

        return ItemResponse.from_orm(db_item)

    @staticmethod
    def scan_item(
        db: Session, item_id: int, scan_quantity: float, location: str = "unknown"
    ) -> ItemResponse:
        """Update existing item quantity (e.g., after consuming)"""
        db_item = db.query(InventoryItem).filter(InventoryItem.id == item_id).first()

        if not db_item:
            raise ValueError("Item not found")

        # Update quantity using scanner value
        db_item.quantity -= scan_quantity
        db_item.location = location  # Optional: Update location

        db.commit()
        return ItemResponse.from_orm(db_item)
