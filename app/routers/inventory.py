from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.repositories.inventory_repository import InventoryRepository
from app.schemas.inventory import StockIncrement,InventoryStockResponse
from app.services.inventory_service import InventoryService
from app.utils.dependencies import require_admin

router = APIRouter(prefix="/inventory", tags=["inventory"])

def get_inventory_service(db:Session = Depends(get_db)) -> InventoryService:
    repo_product = InventoryRepository(db)
    return InventoryService(repo_product)

@router.patch("/{id}",response_model=InventoryStockResponse, status_code=200,dependencies=[Depends(require_admin)])
def update(id:int,data:StockIncrement, service :InventoryService = Depends(get_inventory_service)):
    try:
        return service.increase_stock(id,data.quantity)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))