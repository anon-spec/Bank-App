import bcrypt # for hashing passwords
import uuid # for customer id generation

# customer can create new accounts
class customer:
    '''
    email = User's email
    password = Hashed Passwords
    name - User's legal name
    '''
    def __init__(self, email, password, legal_name, customer_id=None, password_hash=None, accounts=None):
        self.email = email
        self.password_hash = password_hash if password_hash else self._hash_password(password)
        self._legal_name = legal_name
        full_uuid = uuid.uuid4().hex
        self._customer_id = customer_id if customer_id else full_uuid[:10]
        self._accounts = list(accounts) if accounts else []

    @property
    def password(self):
        return "Passwords are write-only"
    
    @property
    def email(self):
        return self._email
    
    @property
    def legal_name(self):
        return self._legal_name

    @legal_name.setter
    def legal_name(self, value):
        if not value or not value.strip():
            raise ValueError("Legal name cannot be empty")
        self._legal_name = value.strip()
    
    @property
    def customer_id(self):
        return self._customer_id
    
    @property
    def accounts(self):
        return self._accounts

    # Setter for Email
    @email.setter
    def email(self, value):
        # basic validation
        if "@" not in value:
            raise ValueError("Invalid email format")
        self._email = value

    # Setter for Password
    @password.setter
    def password(self, value):
        self.password_hash = self._hash_password(value)
    

    # Hashes password for Security
    def _hash_password(self, password):
        pwd_bytes = password.encode("utf-8")
        return bcrypt.hashpw(pwd_bytes, bcrypt.gensalt())
    
    # Checks password
    def check_password(self, attempted_password):
        attempted_byts = attempted_password.encode("utf-8")
        return bcrypt.checkpw(attempted_byts, self.password_hash)
    

    # add account
    def add_account(self, account):
        self._accounts.append(account)

    # View account
    def view_accounts(self):
        return self.accounts

    def view_account_by_number(self, account_id):
        for acct in self.accounts:
            if acct.account_number == account_id:
                return acct
        return None

    def to_dict(self):
        return {
            "customer_id": self.customer_id,
            "email": self.email,
            "legal_name": self.legal_name,
            "password_hash": self.password_hash.decode("utf-8") if isinstance(self.password_hash, bytes) else self.password_hash,
        }

    @classmethod
    def from_dict(cls, data):
        password_hash = data.get("password_hash")
        if isinstance(password_hash, str):
            password_hash = password_hash.encode("utf-8")

        return cls(
            data["email"],
            password="",
            legal_name=data["legal_name"],
            customer_id=data.get("customer_id"),
            password_hash=password_hash,
        )
