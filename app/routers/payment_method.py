from fastapi import  APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.repositories.payment_method_repository import PaymentMethodRepository
from app.schemas.order import PaymentMethodResponse
from app.schemas.payment_method import PaymentMethodCreate
from app.services.payment_method_service import PaymentMethodService
from app.utils.dependencies import require_admin, require_staff

router = APIRouter(prefix="/payment_methods", tags=["payment_method"])

def get_method_service(db : Session = Depends(get_db)) -> PaymentMethodService:
    repo_method = PaymentMethodRepository(db)
    return PaymentMethodService(repo_method)

@router.post("/",response_model=PaymentMethodResponse, status_code=201, dependencies=[Depends(require_admin)])
def create_method(data : PaymentMethodCreate, service : PaymentMethodService = Depends(get_method_service)):
    try:
        return service.create_payment_method(data)
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))
    
@router.get("/", response_model=list[PaymentMethodResponse], status_code=200, dependencies=[Depends(require_staff)])
def get_all(service: PaymentMethodService = Depends(get_method_service)):
    return service.get_all()