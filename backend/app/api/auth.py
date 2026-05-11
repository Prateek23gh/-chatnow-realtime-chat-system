from fastapi import (
    APIRouter,
    HTTPException
)

from app.schemas.user_schema import (
    UserCreate,
    UserLogin
)

from app.db.database import db

from app.core.security import (
    hash_password,
    verify_password
)

from app.core.jwt_handler import (
    create_access_token
)

router = APIRouter()


@router.post("/signup")
async def signup(user: UserCreate):

    existing_user = await db.users.find_one(
        {"email": user.email}
    )

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    hashed_password = hash_password(
        user.password
    )

    new_user = {
        "username": user.username,
        "email": user.email,
        "password": hashed_password
    }

    await db.users.insert_one(new_user)

    return {
        "message": "User created successfully"
    }


@router.post("/login")
async def login(user: UserLogin):

    db_user = await db.users.find_one(
        {"email": user.email}
    )

    if not db_user:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    valid_password = verify_password(
        user.password,
        db_user["password"]
    )

    if not valid_password:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials"
        )

    token = create_access_token(
        {"sub": db_user["email"]}
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }