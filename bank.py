from account import account, checking, savings
from customer import customer
''' Admin class, basic CRUD operations
- Sees all customers
- Sees all accounts
- Delete Customer
- Delete Accounts
- Create Account
Also Deals with currency conversion and money transfers
'''
class bank:
    def __init__(self, customers, accounts):
        self.customers = []
        self.accounts = {}

    @property
    def customers(self):
        return self.customers
    
    @property
    def accounts(self):
        return self.accounts

    # CRUD Operations
    #adds customer based on customerID
    def add_customer(self, customerID):
        self.customers.append(customerID)
        return customerID
    
    # Views Customers
    def view_customers(self):
        return self.customers
    
    # Views Accounts
    def view_accounts(self):
        return self.accounts
    
    #Deletes Customers
    def delete_customer(self, customerID):
        if customerID in self.customers:
            self.customers.remove(customerID)
            return True
        return False

    #Creates account for customer, using parameters such as their customerID, account type (Checking or savings), and initial balance
    def create_account(self, customerID, account_type, balance):
        if customerID not in self.customers:
            return ValueError("Customer not found")
        
        if account_type.lower() == 'c':
            acct = checking(customerID, balance)
        elif account_type.lower() == 's':
            acct = savings(customerID, balance)
        else:
            raise ValueError("Account type cannot be determined")
        
        customer.add_account(acct)
        return acct
    
    #Finds account based on accountID, then removes account if found, returns False otherwise
    def delete_account(self, accountID):
        for customer in self.customers:
            account = customer.view_account_by_number(accountID)
            if account:
                customer.accounts.remove(account)
                return True
        return False



    # Move money between accounts
    def transfer(self, account_type_a, account_type_b, amount, balance):
        pass
