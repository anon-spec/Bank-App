from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware # to prohibit unauthorized endpoints to access api
from bank import bank
from customer import customer
from schemas import AccountCreateRequest, AccountResponse, AccountUpdateRequest, CustomerCreateRequest, CustomerResponse, CustomerUpdateRequest
import uvicorn

app = FastAPI(title="Bank App API")

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "http://localhost:5174",
    "http://127.0.0.1:5174",
    "http://localhost:8000",
    "http://127.0.0.1:8000",
]

# #Prohibits others from accessing api, can also prohibit other methods
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

bank_app = bank([], {})


@app.get("/")
def root():
    return {"message": "Bank App API is running"}

# Customers page should be accessible by Admins only
@app.post("/customers", response_model=CustomerResponse, status_code=status.HTTP_201_CREATED)
def create_customer(payload: CustomerCreateRequest):
    new_customer = customer(payload.email, payload.password, payload.legal_name)
    bank_app.add_customer(new_customer)
    return new_customer


@app.get("/customers", response_model=list[CustomerResponse])
def list_customers():
    return bank_app.view_customers()


@app.get("/customers/{customer_id}", response_model=CustomerResponse)
def get_customer(customer_id: str):
    customer_obj = next((item for item in bank_app.customers if item.customer_id == customer_id), None)
    if customer_obj is None:
        raise HTTPException(status_code=404, detail="Customer not found")
    return customer_obj


@app.patch("/customers/{customer_id}", response_model=CustomerResponse)
def update_customer(customer_id: str, payload: CustomerUpdateRequest):
    try:
        customer_obj = bank_app.update_customer(
            customer_id,
            email=payload.email,
            legal_name=payload.legal_name,
            password=payload.password,
        )
    except ValueError as exc:
        detail = str(exc)
        status_code = 404 if detail == "Customer not found" else 400
        raise HTTPException(status_code=status_code, detail=detail)
    return customer_obj


@app.post("/customers/{customer_id}/accounts", response_model=AccountResponse, status_code=status.HTTP_201_CREATED)
def create_account(customer_id: str, payload: AccountCreateRequest):
    try:
        account_obj = bank_app.create_account(customer_id, payload.account_type, payload.balance)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
    return account_obj

# Customers can access their accounts
@app.get("/accounts", response_model=list[AccountResponse])
def list_accounts():
    return list(bank_app.view_accounts().values())


@app.get("/accounts/{account_number}", response_model=AccountResponse)
def get_account(account_number: str):
    account_obj = bank_app.accounts.get(account_number)
    if account_obj is None:
        raise HTTPException(status_code=404, detail="Account not found")
    return account_obj


@app.patch("/accounts/{account_number}", response_model=AccountResponse)
def update_account(account_number: str, payload: AccountUpdateRequest):
    try:
        account_obj = bank_app.update_account(
            account_number,
            owner_name=payload.owner_name,
            balance=payload.balance,
        )
    except ValueError as exc:
        detail = str(exc)
        status_code = 404 if detail == "Account not found" else 400
        raise HTTPException(status_code=status_code, detail=detail)
    return account_obj

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)