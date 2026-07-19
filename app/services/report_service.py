
from typing import Optional
from app.repositories.order_repository import OrderRepository
from collections import defaultdict

class ReportService():
    def __init__(self,repo_order : OrderRepository):
        self.repo_order = repo_order 
    
    def get_estado_actual(self, status_history) -> str:
        estado = max(status_history, key=lambda x: x.create_at)
        return estado.state
        
    
    def get_producto_mas_vendido(self) -> Optional[str]:
        pedidos = self.repo_order.get_orders() 
        productos = defaultdict(int)
        for pedido in  pedidos:
            estado = self.get_estado_actual(pedido.status_history)
            if estado == "Entregado":
                for detail in  pedido.details:
                    productos[detail.product.name] += detail.quantity
        if not productos:
            return None
        return max(productos, key=productos.get)
    
        