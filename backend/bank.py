import json
from pathlib import Path
from account import account, checking, savings
from customer import customer
from data.database import database


''' Admin class, basic CRUD operations
- Sees all customers
- Sees all accounts
- Delete Customer
- Delete Accounts
- Create Account
Also Deals with currency conversion and money transfers
'''


class bank:
    def __init__(self, customers, accounts, storage_path=None):
        self._storage_path = Path(storage_path) if storage_path else Path(__file__).resolve().parent / "data" / "bank_state.json"
        self._customers = []
        self._accounts = {}
        self.db = database()

        if self._storage_path.exists():
            self._load_state()
        else:
            self._customers = list(customers) if customers else []
            self._accounts = dict(accounts) if accounts else {}
            self._save_state()

    @property
    def customers(self):
        self._load_state()
        return self._customers

    @property
    def accounts(self):
        self._load_state()
        return self._accounts

    def _build_account_from_dict(self, data):
        account_type = data.get("account_type", "account").lower()
        account_cls = {
            "checking": checking,
            "savings": savings,
            "account": account,
        }.get(account_type, account)
        return account_cls.from_dict(data)
    
    # Save data to JSON File
    def save_state(self):
        self._save_state()

    # Load data from JSON File
    def load_state(self):
        self._load_state()

    
    def _save_state(self):
        self._storage_path.parent.mkdir(parents=True, exist_ok=True)

        state = {
            "customers": [item.to_dict() for item in self._customers],
            "accounts": [item.to_dict() for item in self._accounts.values()],
        }

        with self._storage_path.open("w", encoding="utf-8") as file_handle:
            json.dump(state, file_handle, indent=2, ensure_ascii=False)

        # Update DataBase
        self.db.json_data()
        

        

    def _load_state(self):
        if not self._storage_path.exists():
            return

        with self._storage_path.open("r", encoding="utf-8") as file_handle:
            try:
                state = json.load(file_handle)
            except json.JSONDecodeError:
                return

        customers = [customer.from_dict(item) for item in state.get("customers", [])]
        customer_lookup = {item.customer_id: item for item in customers}

        accounts = {}
        for account_data in state.get("accounts", []):
            account_obj = self._build_account_from_dict(account_data)
            accounts[account_obj.account_number] = account_obj
            customer_obj = customer_lookup.get(account_obj.customer_id)
            if customer_obj is not None:
                customer_obj.add_account(account_obj)

        self._customers = customers
        self._accounts = accounts

    # Refreshes current state
    def _refresh_state(self):
        self._load_state()

    # CRUD Operations
    #adds customer based on customerID to db
    def add_customer(self, customer_obj):
        self._refresh_state()
        self._customers.append(customer_obj)
        self._save_state()
        return customer_obj
    
    # Views Customers
    def view_customers(self):
        self._refresh_state()
        return self._customers
    
    # Views Accounts
    def view_accounts(self):
        self._refresh_state()
        return self._accounts
    
    #Deletes Customers
    def delete_customer(self, customerID):
        self._refresh_state()
        for customer_obj in self._customers:
            if customer_obj.customer_id == customerID:
                for account_obj in list(customer_obj.accounts):
                    self._accounts.pop(account_obj.account_number, None)
                self._customers.remove(customer_obj)
                self._save_state()
                return True
        return False

    #Creates account for customer, using parameters such as their customerID, account type (Checking or savings), and initial balance
    def create_account(self, customerID, account_type, balance):
        self._refresh_state()
        customer_obj = next((item for item in self._customers if item.customer_id == customerID), None)
        if customer_obj is None:
            raise ValueError("Customer not found")

        if account_type.lower() == "c":
            acct = checking(customerID, balance, customer_obj.legal_name)
        elif account_type.lower() == "s":
            acct = savings(customerID, balance, customer_obj.legal_name)
        else:
            raise ValueError("Account type cannot be determined")

        customer_obj.add_account(acct)
        self._accounts[acct.account_number] = acct
        self._save_state()
        return acct

    def update_customer(self, customerID, email=None, legal_name=None, password=None):
        self._refresh_state()
        customer_obj = next((item for item in self._customers if item.customer_id == customerID), None)
        if customer_obj is None:
            raise ValueError("Customer not found")

        if email is not None:
            customer_obj.email = email
        if legal_name is not None:
            customer_obj.legal_name = legal_name
        if password is not None:
            customer_obj.password = password

        self._save_state()
        return customer_obj

    def update_account(self, accountID, owner_name=None, balance=None):
        self._refresh_state()
        account_obj = self._accounts.get(accountID)
        if account_obj is None:
            raise ValueError("Account not found")

        if owner_name is not None:
            account_obj._owner_name = owner_name
        if balance is not None:
            account_obj.balance = balance

        self._save_state()
        return account_obj
    
    #Finds account based on accountID, then removes account if found, returns False otherwise
    def delete_account(self, accountID):
        self._refresh_state()
        acct = self._accounts.pop(accountID, None)
        if acct is None:
            return False

        for customer_obj in self._customers:
            existing = customer_obj.view_account_by_number(accountID)
            if existing:
                customer_obj.accounts.remove(existing)
                break
        self._save_state()
        return True

    # Move money between accounts
    def transfer(self, account_type_a, account_type_b, amount, balance):
        pass
