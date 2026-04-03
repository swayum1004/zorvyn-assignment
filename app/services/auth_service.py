from app.config.db import db
from app.utils.security import hash_password, verify_password
from app.utils.jwt import create_access_token

users_collection = db["users"]

def register_user(user_data):
    # check if user exists
    existing = users_collection.find_one({"email": user_data.email})
    if existing:
        raise Exception("User already exists")

    hashed_pw = hash_password(user_data.password)

    user = {
        "name": user_data.name,
        "email": user_data.email,
        "password": hashed_pw,
        "role": user_data.role,
        "is_active": True
    }

    result = users_collection.insert_one(user)
    user["_id"] = str(result.inserted_id)

    return user


def login_user(user_data):
    user = users_collection.find_one({"email": user_data.email})

    if not user:
        raise Exception("Invalid email or password")

    if not verify_password(user_data.password, user["password"]):
        raise Exception("Invalid email or password")

    token = create_access_token({
        "user_id": str(user["_id"]),
        "role": user["role"]
    })

    return {"access_token": token}
