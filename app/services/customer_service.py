from app.schemas.customer import Customer
from app.data.customers  import CUSTOMERS

def get_customer(customer_id: str) -> Customer:
    return CUSTOMERS.get(customer_id)