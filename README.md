# LedgerFlow API

> LedgerFlow API is a banking backend built with FastAPI and SQLite. It supports user authentication, account management, deposits, withdrawals, transfers, and an append-only transaction ledger.


## Features
- JWT-based authentication and password hashing (`pwdlib`)
- Account creation and management
- Account status control: `active` or `frozen`
- Deposits, withdrawals, and transfers
- Atomic database transactions
- Immutable ledger records
- Automatic SQLite database initialization
- Automatic API documentation with Swagger UI

## Tech Stack
- **Database:** Python
- **Framework:** FastAPI
- **Database:** SQLite
- **Validation & Auth:** Pydantic، PyJWT، pwdlib
- **Configuration & Server:** python-dotenv، Uvicorn

## Database Design & Integrity
### Users
* `id` INTEGER Primary key
* `username` TEXT Unique
* `password` TEXT
### Accounts
* `account_id` INTEGER Primary key
* `owner_id` INTEGER Foreign key referencing `users.id`
* `balance` INTEGER
* `status` TEXT (`frozen`, `active`)
### Ledger
* `id` INTEGER Primary key
* `amount` INTEGER
* `source_account` INTEGER
* `destination_account` INTEGER
* `kind` TEXT (`deposit`, `withdrawal`, `transfer`)
* `date_transfer` TEXT 

## API Endpoints

| Method | Endpoint |
| -------- | -------- |
| POST  | /users/register  |
| POST  | /users/login  |
| GET  | /users/me  |
| ---  | -------  |
| POST  | /accounts/add/{balance}  | 
| GET  | /accounts/get/{account_id}  |
| GET  | /accounts/get_all  |
| DELETE  | /accounts/delete/{account_id} |
| ---  | ------- |
| PATCH  | /accounts/status/  |
| POST  | /trans/deposit |
| POST  | /trans/withdraw |
| POST  | /trans/transfer |
| GET  | /trans/get_ledger/{account_id} |

## How to Run Locally

1. Clone the repository and enter its directory:
```
git clone https://github.com/ali-webdev12/ledgerflow_api.git
cd ledgerflow_api
```
2. Create and activate a virtual environment:
```
python -m venv .venv
```
```
# macOS/Linux
source .venv/bin/activate
```
```
# Windows
.venv\Scripts\activate
```
3. Install the dependencies:

```pip install -r requirements.txt```

4. Create a .env file in the project root and set a secret key:

```SECRET_KEY=replace-with-a-secure-random-secret```

5. Start the Server:
```uvicorn main:app --reload --host 127.0.0.1 --port 3000```

The API documentation is available at http://127.0.0.1:3000/docs. The SQLite database and tables are initialized when the application starts.