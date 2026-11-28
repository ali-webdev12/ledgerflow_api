# python3 -m uvicorn main:app --reload --host 127.0.0.1 --port 3000
from fastapi import FastAPI
from routes.accounts import route as accounts_route
from routes.users import route as users_route
from routes.transactions import route as transactions_route

from database.init_db import init_db


app = FastAPI()



app.include_router(users_route)
app.include_router(accounts_route)
app.include_router(transactions_route)

init_db()

