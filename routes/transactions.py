from fastapi import APIRouter, Depends, HTTPException
import database.transactions_db as DB
import auth
from schemas import TransactionBase

route = APIRouter(prefix="/trans")

@route.post("/transfer")
def transfer(input_transfer: TransactionBase, current_user : dict = Depends(auth.get_current_user)):
    amount, source_account_id, destination_account_id = input_transfer.amount, input_transfer.source_account_id, input_transfer.destination_account_id
    
    if source_account_id == destination_account_id:
        raise HTTPException(status_code=400, detail="cant trnsfer between same account")

    result_transfer = DB.transfer(current_user["id"], source_account_id, destination_account_id, amount)
    if result_transfer is None:
        raise HTTPException(status_code=400)
    elif result_transfer is False:
        raise HTTPException(status_code=500)
    
    return {"message" : f"transfer from {source_account_id} to {destination_account_id} successfully"}

@route.post("/deposit")
def deposit(input_deposit: TransactionBase, current_user : dict = Depends(auth.get_current_user)):
    amount, destination_account_id = input_deposit.amount, input_deposit.destination_account_id

    result_deposit = DB.deposit(current_user["id"], destination_account_id, amount)
    if result_deposit is None:
        raise HTTPException(status_code=400)
    elif result_deposit is False:
        raise HTTPException(status_code=500)
    
    return {"message" : f"deposit {amount}$ to {destination_account_id} successfully"}

@route.post("/withdraw")
def withdraw(input_withdraw: TransactionBase, current_user : dict = Depends(auth.get_current_user)):
    amount, source_account_id = input_withdraw.amount, input_withdraw.source_account_id

    result_withdraw = DB.withdraw(current_user["id"], source_account_id, amount)
    if result_withdraw is None:
        raise HTTPException(status_code=400)
    elif result_withdraw is False:
        raise HTTPException(status_code=500)
    
    return {"message" : f"withdraw {amount}$ to {source_account_id} successfully"}

@route.get("/get_ledger/{account_id}")
def get_ledger(account_id : int, current_user : dict = Depends(auth.get_current_user)):

    if not DB.get_account(account_id, current_user["id"]):
        raise HTTPException(status_code=404, detail="account not found")
    
    ledger : list = DB.get_ledger(account_id)
    return {"ledger" : ledger}