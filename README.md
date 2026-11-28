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
# Users
* id
* username
* password
# Accounts
* account_id
* owner_id
* balance
* status
# Ledger
* id
* amount
* source_account
* destination_account
* kind
* date_transfer

## API Endpoints
- اذكر أهم المسارات (Auth, Accounts, Transactions) وطريقتها (GET, POST, PATCH...).

| Column 1 | Column 2 | Column 3 |
| -------- | -------- | -------- |
| Row 1 A  | Row 1 B  | Row 1 C  |
| Row 2 A  | Row 2 B  | Row 2 C  |

## How to Run Locally
1. خطوة نسخ المشروع وتثبيت المكتبات (`requirements.txt`)
2. إعداد ملف `.env`
3. تشغيل السيرفر (`uvicorn main:app --reload`)