
from typing import Optional
from app.repositories.order_repository import OrderRepository
from collections import defaultdict
from app.repositories.product_repository import ProductRepository

class ReportService():
    def __init__(self,repo_order : OrderRepository, repo_product : ProductRepository):
        self.repo_order = repo_order 
        self.repo_product = repo_product
    
    def get_cantidades_por_producto(self,pedidos):
        productos = defaultdict(int)
        for pedido in  pedidos:
            estado = self.get_estado_actual(pedido.status_history)
            if estado == "Entregado":
                for detail in  pedido.details:
                    productos[detail.product.name] += detail.quantity
        return productos
    
    def get_estado_actual(self, status_history) -> str:
        estado = max(status_history, key=lambda x: x.create_at)
        return estado.state
        
    
    def get_producto_mas_vendido(self,pedidos) -> Optional[str]:
        productos = self.get_cantidades_por_producto(pedidos)
        if not productos:
            return None
        return max(productos, key=productos.get)
    
    def get_pedidos_pendientes(self,pedidos) -> int:
        contador = 0
        for pedido in pedidos:
            estado = self.get_estado_actual(pedido.status_history)
            if estado == "Recibido":
                contador +=1
        return contador
    
    def get_productos_stock_bajo(self) -> int:
        products = self.repo_product.get_all()
        contador = 0
        for product in products:
            if product.inventory.stock <= 5:
                contador +=1
        return contador
    
    def get_top_productos(self, pedidos):
        productos = self.get_cantidades_por_producto(pedidos)
        if not productos:
            return []
        top = sorted(productos.items(), key=lambda item: item[1], reverse=True)[:5]
        return [{"nombre": nombre, "cantidad": cantidad} for nombre, cantidad in top]

    def get_report(self) -> dict:
        pedidos = self.repo_order.get_orders()
        report = {
            "producto_mas_vendido": self.get_producto_mas_vendido(pedidos),
            "pedidos_pendientes": self.get_pedidos_pendientes(pedidos),
            "productos_stock_bajo": self.get_productos_stock_bajo(),
            "top_productos": self.get_top_productos(pedidos)
        }
        return report
    