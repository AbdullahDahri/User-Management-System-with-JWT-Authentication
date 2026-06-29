from fastapi import FastAPI,Depends,status, HTTPException
from schemas import UserCreate,UserUpdate, UserResponse,userLogin
from sqlalchemy.orm import Session
from database import SessionLocal,engine,Base
from models import users
from utils import hashing, verify_password
from tokens import create_access_token
from fastapi.security import OAuth2PasswordBearer
from jose import jwt, JWTError
from tokens import SECRET_KEY, ALGORITHM


Base.metadata.create_all(bind=engine)
app = FastAPI()
oauth2_scheme = OAuth2PasswordBearer(
    tokenUrl="login"
)

def get_current_user(
    token: str = Depends(oauth2_scheme)
):

    try:

        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        user_id = payload.get("id")

        return user_id

    except JWTError:
        raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid token"
    )

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {"message":"Welcome to User Management API"}


@app.get("/user",response_model=list[UserResponse])
def get_user(db:Session=Depends(get_db)):
    user=db.query(users).all()
    return user

@app.get("/user/{id}",response_model=UserResponse)
def get_user_by_id(id:int,db:Session=Depends(get_db)):
    user=db.query(users).filter(users.id==id).first()
    if not user:
        raise HTTPException(status_code=404,detail="User not found")
    return user

@app.post("/users/")
def create_user(user: UserCreate, db: Session = Depends(get_db)):

    existing_user = db.query(users).filter(
        users.email == user.email
    ).first()

    if existing_user:
        return {"message": "Email already exists"}
    hashed_password = hashing(user.password)
    new_user = users(
        name=user.name,
        email=user.email,
        age=user.age,
        password=hashed_password
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message": "User created successfully",
        "user": { "id": new_user.id,
                 "name": new_user.name,
                 "email": new_user.email,
                 "age": new_user.age
        }
    }

@app.delete("/users/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):

    user = db.query(users).filter(
        users.id == user_id
    ).first()

    if not user:
        return {"message": "User not found"}

    db.delete(user)
    db.commit()

    return {"message": "User deleted successfully"}

@app.put("/users/{user_id}")
def update_user(
    user_id: int,
    updated_user: UserCreate,
    db: Session = Depends(get_db)
):
    user = db.query(users).filter(users.id == user_id).first()

    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    # Check if another user already has this email
    existing_user = db.query(users).filter(
        users.email == updated_user.email,
        users.id != user_id
    ).first()

    if existing_user:
        raise HTTPException(status_code=400, detail="Email already exists")

    user.name = updated_user.name
    user.email = updated_user.email
    user.age = updated_user.age

    # Hash the new password before saving it
    user.password = hashing(updated_user.password)

    db.commit()
    db.refresh(user)

    return {
        "message": "User updated successfully",
        "user": {
            "id": user.id,
            "name": user.name,
            "email": user.email,
            "age": user.age
        }
    }

@app.patch("/users/{user_id}")

def update_user(
    user_id: int,
    updated_user: UserUpdate,
    db: Session = Depends(get_db)
):

    user = db.query(users).filter(
        users.id == user_id
    ).first()

    if not user:
        return {"message": "User not found"}

    if updated_user.name is not None:
        user.name = updated_user.name

    if updated_user.email is not None:
        user.email = updated_user.email

    if updated_user.age is not None:
        user.age = updated_user.age

    db.commit()

    return {
        "message": "User updated successfully",
        "user": {"id": user.id,
        "name": user.name,
        "email": user.email,
        "age": user.age}
    }

@app.post("/login")
def login(
    user:userLogin,
    db:Session=Depends(get_db)):

    exisiting_user=db.query(users).filter(users.email==user.email).first()
    if not exisiting_user:
        raise HTTPException(status_code=404,detail="Invalid email or password")

    password_verified=verify_password(
            user.password,
            exisiting_user.password)
    if not password_verified:
        return {"message":"Invalid email or password"}
    access_token = create_access_token(
    {
        "id": exisiting_user.id,
        "email": exisiting_user.email
    }
)


    return {
    "access_token": access_token,
    "token_type": "bearer"
}


@app.get("/profile")
def profile(
    user_id = Depends(get_current_user)
):

    return {
        "message":"Welcome",
        "user_id": user_id
    }
