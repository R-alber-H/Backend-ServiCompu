from pydantic import BaseModel,ConfigDict

class StockIncrement(BaseModel):
    quantity: int

class InventoryStockResponse (BaseModel):
    product_id:int
    stock : int
    model_config = ConfigDict(from_attributes=True)