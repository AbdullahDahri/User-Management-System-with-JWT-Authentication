from passlib.context import CryptContext
pwd_manager=CryptContext(schemes=["bcrypt"],deprecated="auto")
def hashing(password:str):
    return pwd_manager.hash(password)

def verify_password(plain_password:str,hashed_passwrd:str):
    return pwd_manager.verify(plain_password,hashed_passwrd)