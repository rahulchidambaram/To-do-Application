from datetime import datetime, timedelta, timezone
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from fastapi.templating import Jinja2Templates
from jose import JWTError, jwt
from passlib.context import CryptContext
from pydantic import BaseModel
from sqlalchemy.orm import Session
from starlette import status

from ..database import get_db
from ..models import Users

router = APIRouter(prefix="/auth", tags=["auth"])

templates = Jinja2Templates(directory="TodoApp/templates")


# Authentication Configuration
# SECRET_KEY is used to sign the JWT tokens. In production, this should be kept secret and stored in environment variables.
SECRET_KEY = "4ceaee9528e508edd936bf0410bc56322cd26fe043289dd5096c32934e6fe15c"
# ALGORITHM specifies the hashing algorithm used for the JWT (HS256 = HMAC with SHA-256).
ALGORITHM = "HS256"

# Password Hashing Setup
# CryptContext handles password hashing and verification using the bcrypt algorithm.
bcrypt_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# OAuth2 Configuration
# OAuth2PasswordBearer tells FastAPI that the token should be sent in the "Authorization" header.
# tokenUrl='auth/token' matches the path of our login endpoint.
oauth2_bearer = OAuth2PasswordBearer(tokenUrl="auth/token")


# Pydantic models for request validation and response formatting
class CreateUserRequest(BaseModel):
    username: str
    email: str
    first_name: str
    last_name: str
    password: str
    role: str
    phone_number: str


class Token(BaseModel):
    access_token: str
    token_type: str


# Database Dependency

# Annotated type hint for cleaner dependency injection in route functions
db_dependency = Annotated[Session, Depends(get_db)]


### Pages ###
@router.get("/login-page")
def render_login_page(request: Request):
    return templates.TemplateResponse(request=request, name="login.html")


@router.get("/register-page")
def render_register_page(request: Request):
    return templates.TemplateResponse(request=request, name="register.html")


### EndPoints ###


def authenticate_user(username: str, password: str, db):
    """
    Verifies if a user exists and if the provided password matches the hashed password in the DB.
    """
    user = db.query(Users).filter(Users.username == username).first()
    if not user:
        # Note: In a real app, you might want to return False here to prevent timing attacks
        # raise HTTPException(
        #     status_code=status.HTTP_401_UNAUTHORIZED,
        #     detail="Could not validate user."
        # )
        return False

    # verify() compares the plain text password with the hashed version in the DB
    if not bcrypt_context.verify(password, user.hashed_password):
        return False
    return user


def create_access_token(
    username: str, user_id: int, role: str, expires_delta: timedelta
):
    """
    Generates a JWT token containing user info and an expiration timestamp.
    """
    encode = {
        "sub": username,  # 'sub' is a standard JWT claim for the Subject (who the token belongs to)
        "id": user_id,
        "role": role,
    }
    expires = datetime.now(timezone.utc) + expires_delta
    encode.update({"exp": expires})  # 'exp' is the standard claim for expiration time
    return jwt.encode(encode, SECRET_KEY, algorithm=ALGORITHM)


# Dependency to validate the JWT from the request header and return the current user
async def get_current_user(token: Annotated[str, Depends(oauth2_bearer)]):
    try:
        # Decodes and verifies the signature of the token using our SECRET_KEY
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        user_id: int = payload.get("id")
        role: str = payload.get("role")

        if username is None or user_id is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Could not validate user",
            )
        return {"username": username, "id": user_id, "role": role}
    except JWTError:
        # Raised if the token is expired, invalid, or has been tampered with
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Could not validate user"
        )


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_user(db: db_dependency, create_user_req: CreateUserRequest):
    """
    Endpoint to register a new user. Hashes the password before storing it.
    """
    create_user_model = Users(
        email=create_user_req.email,
        username=create_user_req.username,
        first_name=create_user_req.first_name,
        last_name=create_user_req.last_name,
        role=create_user_req.role,
        # IMPORTANT: Never store plain text passwords. We hash them using bcrypt.
        hashed_password=bcrypt_context.hash(create_user_req.password),
        is_active=True,
        phone_number=create_user_req.phone_number,
    )

    db.add(create_user_model)
    db.commit()


@router.post("/token", response_model=Token)
async def login_for_access_token(
    db: db_dependency, form_data: Annotated[OAuth2PasswordRequestForm, Depends()]
):
    """
    Endpoint to exchange a username/password for an access token (Login).
    """
    user = authenticate_user(form_data.username, form_data.password, db)

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Could not validate user"
        )

    # Create a token that expires in 20 minutes
    token = create_access_token(
        user.username, user.id, user.role, timedelta(minutes=20)
    )
    return {"access_token": token, "token_type": "bearer"}
