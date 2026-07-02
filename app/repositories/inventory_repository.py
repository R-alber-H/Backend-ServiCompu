from sqlalchemy.orm import Session, joinedload
from app.models.inventory import Inventory

class InventoryRepository:
    def __init__(self, db : Session):
        self.db = db
    
    def get_by_product_id(self, id_product: int):
        return (self.db.query(Inventory).filter(Inventory.product_id == id_product).first())
    
    def decrease_stock(self,inventory : Inventory , quantity: int):
        inventory.stock -= quantity
        return inventory
    
    def increase_stock(self, inventory : Inventory, quantity: int):
        inventory.stock += quantity
        return inventory