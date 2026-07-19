from sqlalchemy.orm import Session
from fastapi import APIRouter, Depends
from app.database import get_db
from app.repositories.order_repository import OrderRepository
from app.repositories.product_repository import ProductRepository
from app.schemas.report import DashboardResponse
from app.services.report_service import ReportService
from app.utils.dependencies import require_admin 

router = APIRouter(prefix="/reports/dashboard",tags=["report"])

def get_report_service(db:Session = Depends(get_db)) -> ReportService:
    repo_order = OrderRepository(db)
    repo_product = ProductRepository(db)
    return ReportService(repo_order,repo_product)

@router.get(path="/",response_model=DashboardResponse,status_code=200,dependencies=[Depends(require_admin )])
def get_all(service:ReportService = Depends(get_report_service)):
    return service.get_report()
