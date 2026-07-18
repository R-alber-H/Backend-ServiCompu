from sqlalchemy.orm import Session
from app.models.payment_methods import PaymentMethod
from app.repositories.base_repository import BaseRepository

class PaymentMethodRepository(BaseRepository[PaymentMethod]):
    def __init__(self, db: Session):
        super().__init__(db, PaymentMethod)