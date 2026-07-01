from pydantic import BaseModel, EmailStr
from typing import Optional

class CustomerCreate(BaseModel):
    name: str
    dni: str
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    
class OrderDetailRequest(BaseModel):
    product_id : int
    quantity : int

class OrderDetailInterno(BaseModel):
    product_id : int
    quantity : int
    unit_price : float

class OrderCreateInterno(BaseModel):
    user_id : int
    payment_method_id : int
    is_delivery : bool
    delivery_address : Optional[str] = None
    total : float
    details : list[OrderDetailInterno]

class OrderRequest(BaseModel):
    customer: CustomerCreate
    details : list[OrderDetailRequest]
    payment_method_id: int
    is_delivery: bool
    delivery_address: Optional[str] = None
    