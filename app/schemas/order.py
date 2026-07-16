from pydantic import BaseModel, ConfigDict, EmailStr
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

class CustomerResponse(BaseModel):
    name: str
    dni: str
    phone: Optional[str] = None
    email: Optional[EmailStr] = None
    model_config = ConfigDict(from_attributes=True)

class ProductResponse(BaseModel):
    name : str
    model_config = ConfigDict(from_attributes=True)
    
class OrderDetailResponse(BaseModel):
    product : ProductResponse
    quantity : int
    unit_price: float
    model_config = ConfigDict(from_attributes=True)

class PaymentMethodResponse(BaseModel):
    name :str
    model_config = ConfigDict(from_attributes=True)

class StatusHistoryResponse(BaseModel):
    state : str
    model_config = ConfigDict(from_attributes=True)
    
class OrderResponse(BaseModel):
    id : int
    is_delivery : bool
    delivery_address : Optional[str] = None
    total :float
    user : CustomerResponse
    details : list[OrderDetailResponse]
    payment_method : PaymentMethodResponse
    status_history : list[StatusHistoryResponse]
    model_config = ConfigDict(from_attributes=True)
