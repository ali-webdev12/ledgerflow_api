from fastapi import APIRouter, HTTPException, Depends
import database.account_db as DB
from schemas import StatusBase
import auth

route = APIRouter(prefix="/accounts")

@route.post("/add/{balance}")
def create_account(balance : int, current_user : dict = Depends(auth.get_current_user)):
    if balance < 0:
        raise HTTPException(status_code=400, detail="balace cant be less than 0")
    
    account_id = DB.add_account(current_user["id"], balance)
    if account_id:
        return {"account_id" : account_id, "balance" : balance}
    else:
        raise HTTPException(status_code=500, detail="failed to create account")


@route.get("/get/{account_id}")
def get_account(account_id : int, current_user : dict = Depends(auth.get_current_user)):

    account = DB.get_account(account_id, current_user["id"])
    if not account:
        raise HTTPException(status_code=404)

    return {"account" : account}

@route.get("/get_all")
def get_my_accounts(current_user : dict = Depends(auth.get_current_user)):
    accounts = DB.get_all_accounts(current_user["id"])

    return {"Accounts" : accounts}

@route.delete("/delete/{account_id}")
def delete_account(account_id : int, current_user : dict = Depends(auth.get_current_user)):
    is_deleted = DB.delete_account(current_user["id"], account_id)
    if not is_deleted:
        raise HTTPException(status_code=404, detail=f"account : {account_id} not found")
    return {"deleted_account_id" : account_id}

@route.patch("/status/")
def change_status(input_status : StatusBase, current_user : dict = Depends(auth.get_current_user)):
    status, account_id = input_status.status,  input_status.account_id

    if status not in ("active", "frozen"):
        raise HTTPException(status_code=400)

    if not DB.change_status_account(status, account_id, current_user["id"]):
        raise HTTPException(status_code=404)

    return {"account_id": account_id, "status": status}