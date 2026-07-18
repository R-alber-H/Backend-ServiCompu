from app.models.order import Order
from app.models.order_status_history import OrderStatusHistory
from app.repositories.inventory_repository import InventoryRepository
from app.repositories.order_repository import OrderRepository
from app.repositories.order_status_repository import OrderStatusRepository
from app.repositories.product_repository import ProductRepository
from app.repositories.user_repositorry import UserRepository
from app.schemas.order import  OrderDetailInterno, OrderRequest
from app.services.user_service import UserService
from app.core.order_states import VALID_TRANSITIONS

class OrderService():
    
    def __init__(self, repo_order:OrderRepository, repo_inventory : InventoryRepository, repo_product : ProductRepository, user_service : UserService, repo_status :OrderStatusRepository):
        
        self.repo_order = repo_order
        self.repo_inventory = repo_inventory
        self.repo_product = repo_product
        self.user_service = user_service
        self.repo_status = repo_status
        
    def create_order(self, order_request : OrderRequest ):
        try:
            
            price_total = 0
            details_interno = []
            inventories = {}
            
            for detail in order_request.details:
                product = self.repo_product.get_by_id(detail.product_id)
                if not product:
                    raise ValueError("Producto no encontrado")
                inventory = self.repo_inventory.get_by_product_id(detail.product_id)
                if inventory.stock < detail.quantity:
                    raise ValueError("No hay suficiente stock")
                inventories[detail.product_id] = inventory
                price_total += product.price * detail.quantity
                new_order_detail = OrderDetailInterno(
                    product_id = detail.product_id,
                    quantity = detail.quantity,
                    unit_price = product.price
                )
                details_interno.append(new_order_detail)
            
            user = self.user_service.get_or_create_customer(order_request.customer)
            new_order = Order(
                user_id = user.id,
                payment_method_id = order_request.payment_method_id,
                is_delivery = order_request.is_delivery,
                delivery_address = order_request.delivery_address,
                total = price_total
            )
            order = self.repo_order.create_order(new_order,details_interno)
            
            for detail in details_interno:
                inventory = inventories[detail.product_id]
                self.repo_inventory.decrease_stock(inventory,detail.quantity)
            new_order_status = OrderStatusHistory(
                order_id = new_order.id,
                state = "Recibido"
            )
            self.repo_status.create_status_history(new_order_status)
            self.repo_order.db.commit()
            self.repo_order.db.refresh(order)
            return order
        except Exception:
            self.repo_order.db.rollback()
            raise 
          
    def get_orders(self):
        return self.repo_order.get_orders()             
    
    def change_order_status(self, order_id: int, new_state: str):
        try:
            order = self.repo_order.order_by_id(order_id)
            if not order:
                raise ValueError("Pedido no encontrado")

            latest_status = self.repo_status.get_latest_status(order_id)
            current_state = latest_status.state

            if new_state not in VALID_TRANSITIONS.get(current_state, []):
                raise ValueError(f"No se puede pasar de {current_state} a {new_state}")

            if new_state == "Cancelado":
                for detail in order.details:
                    inventory = self.repo_inventory.get_by_product_id(detail.product_id)
                    self.repo_inventory.increase_stock(inventory, detail.quantity)

            new_status = OrderStatusHistory(order_id=order_id, state=new_state)
            self.repo_status.create_status_history(new_status)

            self.repo_order.db.commit()
            return new_status
        except Exception:
            self.repo_order.db.rollback()
            raise        