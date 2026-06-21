from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session

from app.config.settings import settings
from app.database.session import get_db
from app.models.item import InventoryItem
from app.schemas.item import ItemCreate, ItemResponse, ItemUpdate
from app.services.inventory import InventoryService

app = FastAPI(
    title="Kitchen Pantry Inventory API",
    version="1.0",
    description="Manage your kitchen pantry with simple tracking",
)


@app.post("/items/", response_model=ItemResponse)
async def create_item(item: ItemCreate, db: Session = Depends(get_db)):
    return InventoryService.add_item(db=db, item_data=item)


@app.get("/items/{item_id}", response_model=ItemResponse)
def read_item(
    item_id: int,
    db: Session = Depends(get_db),
):
    db_item = db.query(InventoryItem).filter(InventoryItem.id == item_id).first()
    if not db_item:
        raise HTTPException(status_code=404, detail="Item not found")
    return ItemResponse.from_orm(db_item)


@app.put("/items/{item_id}", response_model=ItemResponse)
def update_item(
    item_id: int,
    item_update: ItemUpdate,
    db: Session = Depends(get_db),
):
    return InventoryService.update_item(db=db, item_id=item_id, update_data=item_update)


# Future integration endpoint (kept disabled in v1)
@app.post("/items/{item_id}/sync", include_in_schema=False)  # Hidden from docs
async def sync_with_external_service(
    item_id: int,
    db: Session = Depends(get_db),
    external_service: str = "mealie",  # Can be added later
):
    if not settings.ENABLE_MEALIE_INTEGRATION:
        raise HTTPException(status_code=403, detail="External integration disabled")

    # This is where Mealie sync would happen later!
    return {"status": "synced", "external_id": f"mealie-{item_id}"}
