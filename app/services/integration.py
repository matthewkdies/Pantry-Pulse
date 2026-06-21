# services/integration.py (skeleton for v2)
class IntegrationManager:
    def __init__(self, service_type: str):
        self.service_type = service_type  # "mealie", "wholesome"

    async def sync_item(self, item_id: int) -> dict:
        if self.service_type == "mealie":
            # Actual Mealie API call here
            return {"status": "synced"}
