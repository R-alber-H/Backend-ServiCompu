from sqlalchemy.orm import Session, joinedload
from app.models.order_status_history import OrderStatusHistory

class OrderStatusRepository:
    def __init__(self, db : Session):
        self.db = db
        
    def create_status_history(self, order_status : OrderStatusHistory):
        self.db.add(order_status)
        self.db.flush()
        return order_status
    
    def get_latest_status(self, order_id):
        return (
            self.db.query(OrderStatusHistory)
            .filter(OrderStatusHistory.order_id == order_id)
            .order_by(OrderStatusHistory.create_at.desc())
            .first()
        )