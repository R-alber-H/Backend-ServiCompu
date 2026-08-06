
from typing import Optional
from pydantic import BaseModel

class TopProductoResponse(BaseModel):
    nombre: str
    cantidad: int

class DashboardResponse(BaseModel):
    producto_mas_vendido: Optional[str] = None
    pedidos_pendientes: int
    productos_stock_bajo: int
    top_productos: list[TopProductoResponse]