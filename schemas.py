from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict

# Request to Create Customer
class CustomerCreateRequest(BaseModel):
    email: str
    password: str
    legal_name: str

# Request to create accounr
class AccountCreateRequest(BaseModel):
    account_type: str
    balance: float = 0.0

    
# Reponse for account
class AccountResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    account_number: str
    customer_id: str
    owner_name: Optional[str] = None
    balance: float

# Response for Customer
class CustomerResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    customer_id: str
    email: str
    legal_name: str
    accounts: list[AccountResponse]