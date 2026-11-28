import jwt
import os
from datetime import datetime, timedelta, timezone
from fastapi import HTTPException, Header
from dotenv import load_dotenv

load_dotenv()

key_sec = os.getenv("SECRET_KEY")

def create_token(user_id : int, username : str) -> str:
    now = datetime.now(timezone.utc)
    payload :dict = {
        "sub" : username,
        "user_id" : user_id,
        "iat" : now,
        "exp" : now + timedelta(minutes=90)
    }
    
    return jwt.encode(payload, key_sec, algorithm="HS256")

def verifi_token(authorization : str) -> dict:
    parts = authorization.split(" ", 1)

    if (len(parts) != 2) or (not parts[0].lower() == "bearer"):
        raise HTTPException(status_code=401, detail="Invalid authorization header")

    token = parts[1]

    try:
        payload :dict = jwt.decode(token, key_sec, algorithms=["HS256"])
        username_token = payload["sub"]
        user_id_token = payload["user_id"]
        if (not username_token) or (not user_id_token):
            raise HTTPException(status_code=401)

        return {"id" : user_id_token, "username" : username_token}
    
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token has expired")
    except jwt.PyJWTError:
        raise HTTPException(status_code=401)

def get_current_user(authorization : str | None = Header(default=None)) -> dict:
    if (not authorization):
        raise HTTPException(status_code=401, detail="Missing Authorization header")
    
    current_user :dict = verifi_token(authorization)

    return current_user