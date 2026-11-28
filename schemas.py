from pydantic import BaseModel, Field

class UserBase(BaseModel):
    username : str
    password : str

class StatusBase(BaseModel):
    account_id : int
    status : str

class TransactionBase(BaseModel):
    amount : int = Field(..., gt=0)
    destination_account_id : int | None 
    source_account_id : int | None