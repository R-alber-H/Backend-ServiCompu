from app.repositories.inventory_repository import InventoryRepository
from app.repositories.product_repository import ProductRepository

class InventoryService():
    def __init__(self,repo_inventory : InventoryRepository):
        self.repo_inventory = repo_inventory
    
    def increase_stock(self, product_id: int, quantity: int):
        try:
            exists_inventory = self.repo_inventory.get_by_product_id(product_id)
            if not exists_inventory :
                raise ValueError("Producto no encontrado en inventario")
            if quantity <= 0:
                raise ValueError("La cantidad debe ser mayor que cero")
            inventory = self.repo_inventory.increase_stock(exists_inventory,quantity)
            self.repo_inventory.db.commit()
            self.repo_inventory.db.refresh(inventory)
            return inventory
        except Exception:
            self.repo_inventory.db.rollback()
            raise
        
        
        