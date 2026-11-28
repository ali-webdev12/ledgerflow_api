# LedgerFlow API

> LedgerFlow API is a banking backend built with FastAPI and SQLite. It supports user authentication, account management, deposits, withdrawals, transfers, and an append-only transaction ledger.


## Features
- JWT-based authentication
- Password hashing
- Account creation and management
- Account status control: `active` or `frozen`
- Deposits, withdrawals, and transfers
- Atomic database transactions
- Immutable ledger records
- Automatic SQLite database initialization
- Automatic API documentation with Swagger UI

## Tech Stack
- Python
- FastAPI
- SQLite
- Pydantic
- PyJWT
- pwdlib
- python-dotenv
- Uvicorn

## Database Design & Integrity
### Users
* id
* username
* password
### Accounts
* account_id
* owner_id
* balance
* status
### Ledger
* id
* amount
* source_account
* destination_account
* kind
* date_transfer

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
| POST  | //trans/transsfer |
| GET  | /trans/get_ledger/{account_id} |

## How to Run Locally
1. خطوة نسخ المشروع وتثبيت المكتبات (`requirements.txt`)
2. إعداد ملف `.env`
3. تشغيل السيرفر (`uvicorn main:app --reload`)

1. Clone the repository and enter its directory:
```
git clone https://github.com/ali-webdev12/ledgerflow_api.git
cd ledgerflow_api
```