import bcrypt # for hashing passwords
import uuid # for customer id generation

# customer can create new accounts
class customer:
    '''
    email = User's email
    password = Hashed Passwords
    name - User's legal name
    '''
    def __init__(self, email, password, legal_name):
        self.email = email
        self.password_hash = self._hash_password(password)
        self._legal_name = legal_name
        full_uuid = uuid.uuid4().hex
        self.customer_id = full_uuid[:10]
        self.accounts = []

    @property
    def password(self):
        return "Passwords are write-only"
    
    @property
    def email(self):
        return self._email
    
    @property
    def legal_name(self):
        return self._legal_name
    
    @property
    def customer_id(self):
        return self.customer_id
    
    @property
    def accounts(self):
        return self.accounts

    # Setter for Email
    @email.setter
    def email(self, value):
        # basic validation
        if "@" not in value:
            return ValueError("Invalid email format")
        self._email = value

    # Setter for Password
    @password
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
        self.accounts.append(account)

    # View account
    def view_accounts(self):
        return self.accounts

    def view_account_by_number(self, account_id):
        for acct in self.accounts:
            if acct.account_number == account_id:
                return acct
        return None
