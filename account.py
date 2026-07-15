import uuid # for account number generation
import datetime # for timestamp

class account:
    '''
    account_number = Generated 10-digit unique number representing account
    balance = Remaining Balance in account
    transaction_history = Account's Transaction History
    '''
    def __init__(self, customer_id, balance=0.00, owner_name=None, account_number=None, transaction_history=None):
        full_uuid = uuid.uuid4().hex
        self._customer_id = customer_id
        self._account_number = account_number if account_number else full_uuid[:10]
        self._balance = float(balance)
        self._owner_name = owner_name
        self.__transaction_history = list(transaction_history) if transaction_history else []
        
    
    # Encapsulation should be applied
    @property
    def account_number(self):
        return self._account_number


    @property
    def balance(self):
        return self._balance
    
    @property
    def customer_id(self):
        return self._customer_id

    @property
    def owner_name(self):
        return self._owner_name

    @property
    def transaction_history(self):
        return self.__transaction_history
    
    
    # Setter for balance
    @balance.setter
    def balance(self, value):
        self._balance = float(value)

    

    
    # View account details, such as account id and balance
    def view_account(self):
        owner = self.owner_name if self.owner_name else self.customer_id
        return f"\nAccount: {self.account_number}\nOwner: {owner}\nRemaining Balance: {self.balance}"

    # Deposit money onto Checking/Saving account
    def deposit(self, amount):
        if not isinstance(amount, (float, int)):
            raise TypeError(f"\nDeposit amount must be a number, current type is {type(amount)}")

        if amount < 1.0:
            return "\nError: deposit amount must be at least $1.00"
        self.balance += amount
        self.log_transaction(transaction_type="deposit", amount=amount)

        return f"\nSucessfully deposited {amount}, balance is {self._balance:.2f}"

    # Withdraw money from Checking/Saving account
    def withdraw(self, amount):
        # if user wants to withdraw when balance is negative, decline it
        if self._balance < 0.00:
            raise ValueError("\nInsufficient Funds, Please Deposit before withdrawing from account")
        
        # if amount is less than a dollar, give error
        if amount < 1.00:
            raise ValueError("\nWithdrawal amount must be at least $1.00")

        # if user wants to withdraw more than balance, allow it and apply $15 overdraft fee
        if amount > self._balance:
            self.balance -= (amount + 15.00)

        else:
            self._balance -= amount
        

        self.log_transaction(transaction_type="withdrawal", amount=-amount)
        return f"\nWithdrew ${amount}, balance is {self._balance:.2f}"


    # log transaction, contains relevant info, such as time, type, amount, and remaining balance in account
    def log_transaction(self, transaction_type, amount):
        record = {
            "timestamp": datetime.datetime.now(datetime.UTC), # curr date in UTC format
            "type": transaction_type,
            "amount": amount, 
            "current_balance": self.balance
        }
        self.__transaction_history.append(record)


    # View transaction history
    def view_transactions(self, account_number, type):
        if not self.__transaction_history:
            return "\nNo transactions recorded"
        
        statement = f"Statement for Account {self._account_number}\n"

        for transaction in self.__transaction_history:
            statement += (
                f"Timestamp: [{transaction['timestamp']}] - "
                f"Transaction Type: [{transaction['type']}] - "
                f"Amount: $[{transaction['amount']}] - "
                f"Balance: [{transaction['current_balance']}]\n"
            )
        
        return statement

    def to_dict(self):
        return {
            "account_type": self.__class__.__name__,
            "account_number": self.account_number,
            "customer_id": self.customer_id,
            "owner_name": self.owner_name,
            "balance": self.balance,
            "transaction_history": [
                {
                    **transaction,
                    "timestamp": transaction["timestamp"].isoformat() if hasattr(transaction["timestamp"], "isoformat") else transaction["timestamp"],
                }
                for transaction in self.transaction_history
            ],
        }

    @classmethod
    def from_dict(cls, data):
        transaction_history = []
        for transaction in data.get("transaction_history", []):
            record = dict(transaction)
            timestamp = record.get("timestamp")
            if isinstance(timestamp, str):
                record["timestamp"] = datetime.datetime.fromisoformat(timestamp)
            transaction_history.append(record)

        return cls(
            customer_id=data["customer_id"],
            balance=data.get("balance", 0.0),
            owner_name=data.get("owner_name"),
            account_number=data.get("account_number"),
            transaction_history=transaction_history,
        )

    

# subclass to parent class, initializes checking account (Inheritence)
class checking(account):
    minimum_balance=1500
    monthly_fee=15.00

    def __init__(self, customer_id, balance=0.00, owner_name=None, account_number=None, transaction_history=None):
        super().__init__(customer_id, balance, owner_name, account_number, transaction_history)
        


    # Do this later once db has been created
    # If minimum account balance is not met, charges monthly fee on the first of every month (based in UTC)
    def monthly_balance(self):
        if self._balance < self.minimum_balance:
            self._balance -= self.monthly_fee
            self.log_transaction(transaction_type="Monthly Fee", amount=-self.monthly_fee)
            raise ValueError(f"Minimum Balance not met, fee has been applied \nNew balance: ${self._balance}")
        
        
        return "\nMinimum balance met, no fee applied"


# subclass to parent class, initializes savings account (Inheritence)
class savings(account):
    APY = 0.04
    def __init__(self, customer_id, balance=0.00, owner_name=None, account_number=None, transaction_history=None):
        super().__init__(customer_id, balance, owner_name, account_number, transaction_history)

    # do this later 
    # Adds accrued interest onto savings account, (daily? annually?)
    def interest(self):
        pass


