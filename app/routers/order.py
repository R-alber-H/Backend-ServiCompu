from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends, HTTPException
from app.database import get_db
from app.repositories.inventory_repository import InventoryRepository
from app.repositories.order_repository import OrderRepository
from app.repositories.order_status_repository import OrderStatusRepository
from app.repositories.product_repository import ProductRepository
from app.repositories.role_repository import RoleRepository
from app.repositories.user_repositorry import UserRepository
from app.schemas.order import OrderRequest, OrderResponse
from app.services.order_service import OrderService
from app.services.user_service import UserService
from app.utils.dependencies import require_staff

router = APIRouter(prefix="/orders", tags=["order"])

def get_order_service(db : Session = Depends(get_db)) -> OrderService:
    repo_order = OrderRepository(db)
    repo_inventory = InventoryRepository(db)
    repo_product = ProductRepository(db)
    repo_user = UserRepository(db)
    repo_role = RoleRepository(db)
    user_service = UserService(repo_user,repo_role)
    repo_status = OrderStatusRepository(db)
    return OrderService(repo_order, repo_inventory, repo_product, user_service, repo_status)

@router.post("/",response_model=OrderResponse,status_code=201,dependencies=[Depends(require_staff)])
def create_order(order : OrderRequest, service : OrderService = Depends(get_order_service)):
    try:
        return service.create_order(order)
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))

@router.get("/", response_model=list[OrderResponse], status_code=200,dependencies=[Depends(require_staff)])
def get_orders(service : OrderService = Depends(get_order_service)):
    return service.get_orders()