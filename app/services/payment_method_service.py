from app.models.payment_methods import PaymentMethod
from app.repositories.payment_method_repository import PaymentMethodRepository
from app.schemas.payment_method import PaymentMethodCreate

class PaymentMethodService():
    def __init__(self, repo : PaymentMethodRepository):
        self.repo = repo
        
    def create_payment_method(self, method : PaymentMethodCreate):
        exist_method = self.repo.get_by_name(method.name)
        if exist_method :
            raise ValueError("El metodo de pago ya esta registrado")
        new_method = PaymentMethod(
            name = method.name
        )
        return self.repo.create(new_method)
    
    def get_all(self):
        return self.repo.get_all()