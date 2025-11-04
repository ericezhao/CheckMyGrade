"""
LoginUser class with SHA256 password hashing
"""

import hashlib

class hashFunction:
    def getHashValue(self, message):
        return hashlib.sha256(message.encode('utf-8')).hexdigest()
    
class LoginUser:
    
    def __init__(self, email_id, password, role):
        self.email_id = email_id
        self.password = password
        self.role = role
        self.hash_obj = hashFunction()
        self.encrypted_password = self.encrypt_password(password)
        self.is_logged_in = False
    
    def encrypt_password(self, password):
        """Hash password using SHA256"""
        return self.hash_obj.getHashValue(password)
    
    def decrypt_password(self, encrypted_password, input_password):
        """Compare the newly generated hash with the stored password"""
        hashed_input = self.encrypt_password(input_password)
        return encrypted_password == hashed_input
    
    def login(self, email_id, password):
        if email_id != self.email_id:
            print(f"Invalid email id: {email_id}")
            return False
            
        if not self.decrypt_password(self.encrypted_password, password):
            print(f"Invalid password for email id: {email_id}")
            return False
        
        self.is_logged_in = True
        print(f"Login successful")
        return True
    
    def logout(self):
        self.is_logged_in = False
        print(f"Logout successful")
        return True
    
    def change_password(self, old_password, new_password):
        # Verify old password by comparing hashes
        if not self.decrypt_password(self.encrypted_password, old_password):
            print(f"Your password is incorrect.")
            return False
        # Store new hashed password
        self.password = new_password
        self.encrypted_password = self.encrypt_password(new_password)
        return True
    
    def to_dict(self):
        """Convert login user to dictionary for CSV writing"""
        return {
            'User_id': self.email_id,
            'Password': self.password,  # Store original plain password
            'Role': self.role
        }
    
    @classmethod
    def from_dict(cls, data):
        """Create LoginUser from dictionary"""
        # Create instance with plain password from CSV
        return cls(
            email_id=data.get('User_id', ''),
            password=data.get('Password', ''),  # Plain password from CSV
            role=data.get('Role', '')
        )
    
    def validate_email(self, email):
        """Basic email validation"""
        if not email or '@' not in email:
            return False
        return True
    
    def search_by_email(self, login_users_list, email_address):
        """Search for login user by email in a list"""
        for login_user in login_users_list:
            if hasattr(login_user, 'email_id') and login_user.email_id == email_address:
                return login_user
        return None

