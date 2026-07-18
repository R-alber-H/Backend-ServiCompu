
from sqlalchemy.orm import Session, joinedload
from app.models.order import Order
from app.models.order_detail import OrderDetail
from app.schemas.order import OrderDetailInterno

class OrderRepository:
    def __init__(self, db : Session):
        self.db = db
    
    def create_order(self,order : Order, details : list[OrderDetailInterno]):
        self.db.add(order)
        self.db.flush()
        for detail in details:
            new_detail = OrderDetail(
                order_id = order.id,
                product_id = detail.product_id,
                quantity = detail.quantity,
                unit_price = detail.unit_price
            )
            self.db.add(new_detail)
        self.db.flush()
        return order

    def get_orders(self) -> list[Order]:
        return(
            self.db.query(Order)
            .options(joinedload(Order.user))
            .options(joinedload(Order.details).joinedload(OrderDetail.product))
            .options(joinedload(Order.payment_method))
            .options(joinedload(Order.status_history))
            .all()
        )
    
    def order_by_id(self,id : int) -> Order | None:
        return(
            self.db.query(Order)
            .filter(Order.id == id)
            .first()
        )