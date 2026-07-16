# admin classes, deals with CRUD operations for banking application
'''
Admin should be able to
- Add customer/accounts
- Update Info in each class
- View Customer and accounts
- Delete Customer and Accounts

'''
from backend.bank import bank
import uuid


class Admin(bank):
    # instead of traditional username/password, admins would login with their admin_id/key
    def __init__(self, admin_id):
        full_uuid = uuid.uuid4.hex()
        self._admin_id = admin_id if admin_id else full_uuid[:10]
    

    @property
    def admin_id(self):
        return self.admin_id
    
