from fastapi import APIRouter, HTTPException, Depends
from schemas import UserBase
from pwdlib import PasswordHash
import database.users_db as DB
from database.account_db import get_all_accounts
import auth

route = APIRouter(prefix="/users")
password_hash = PasswordHash.recommended()

@route.post("/register")
def register_account(input_user : UserBase):

    hashed_password = password_hash.hash(input_user.password)

    new_user :dict = {
        "username" : input_user.username,
        "password" : hashed_password,
        }

    if DB.add_user(new_user):
        return {"user" : input_user.username}
    else:
        raise HTTPException(status_code=409, detail="username already exists")


@route.post("/login")
def login_account(input_user : UserBase):

    user = DB.get_user(input_user.username)
    if not user:
        raise HTTPException(status_code=401)
    is_valid = password_hash.verify(input_user.password, user["password"])
    if not is_valid:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = auth.create_token(user["id"], user["username"])
    return {"token" : f"Bearer {token}"}

@route.get("/me")
def get_my_profile(current_user : dict = Depends(auth.get_current_user)):
    user :dict = DB.get_user(current_user["username"])
    accounts :list = get_all_accounts(current_user["id"])

    return {"username" : current_user["username"], "id" : current_user["id"], "accounts" : accounts}