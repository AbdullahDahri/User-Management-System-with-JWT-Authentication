from jose import jwt
from datetime import datetime, timedelta

SECRET_KEY = "3c34346a808d1d34e8299d9dd7b4f46ebcd233cdb998746e6abf4f3aa3659c56"
ALGORITHM = "HS256"
def create_access_token(data: dict):

    to_encode = data.copy()

    expire = datetime.utcnow() + timedelta(minutes=30)

    to_encode.update({
        "exp": expire
    })

    token = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token