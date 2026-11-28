import sqlite3
from database.init_db import database_file
from database.account_db import get_account

def transfer(sender_id : int, source_account_id : int, destination_account_id: int, amount : int) -> bool | None:
    conn = sqlite3.connect(database_file)
    try:
        cursor = conn.cursor()
        # 1
        cursor.execute('''
            UPDATE accounts 
            SET balance = balance - ?
            WHERE account_id = ? AND owner_id = ? AND status = 'active'
        ''', (amount, source_account_id, sender_id))
        if cursor.rowcount <= 0:
            conn.rollback()
            return None
        # 2
        cursor.execute('''
            UPDATE accounts 
            SET balance = balance + ?
            WHERE account_id = ? AND status = 'active'
        ''', (amount, destination_account_id))
        if cursor.rowcount <= 0: 
            conn.rollback()
            return None
        # 3
        create_ledger(cursor)

        
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        conn.rollback()
        return None
    except sqlite3.Error:
        conn.rollback()
        return False
    finally:
        conn.close()

def deposit(sender_id : int, destination_account_id: int, amount : int) -> bool | None:

    conn = sqlite3.connect(database_file)
    try:
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE accounts 
            SET balance = balance + ?
            WHERE account_id = ? AND owner_id = ? AND status = 'active'
        ''', (amount, destination_account_id, sender_id))
        if cursor.rowcount <= 0:
            conn.rollback()
            return None

        create_ledger(cursor, amount, None, destination_account_id)
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        conn.rollback()
        return None
    except sqlite3.Error:
        conn.rollback()
        return False
    finally:
        conn.close()

def withdraw(sender_id : int, source_account_id: int, amount : int) -> bool | None:
    conn = sqlite3.connect(database_file)

    try:
        cursor = conn.cursor()
        cursor.execute('''
            UPDATE accounts 
            SET balance = balance - ?
            WHERE account_id = ? AND owner_id = ? AND status = 'active'
        ''', (amount, source_account_id, sender_id))
        if cursor.rowcount <= 0:
            conn.rollback()
            return None

        create_ledger(cursor, amount, source_account_id, None)
        conn.commit()
        return True
    except sqlite3.IntegrityError:
        conn.rollback()
        return None
    except sqlite3.Error:
        conn.rollback()
        return False
    finally:
        conn.close()

def create_ledger(cursor, amount : int, source_account_id : int | None, destination_account_id : int | None):
    if source_account_id is None:
        kind = "deposit"
    elif destination_account_id is None:
        kind = "withdraw"
    else:
        kind = "transfer"
    
    cursor.execute('''
        INSERT INTO ledger (amount, source_account, destination_account, kind)
        VALUES (?, ?, ?, ?)
    ''', (amount, source_account_id, destination_account_id, kind))

def get_ledger(id_account : id) -> list:
    try:
        conn = sqlite3.connect(database_file)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute('''
            SELECT * from ledger WHERE source_account = ? OR destination_account = ?
            ORDER BY date_transfer DESC, id DESC
        ''', (id_account, id_account))

        ledger_rows = cursor.fetchall()
        if ledger_rows:
            return [dict(item) for item in ledger_rows]
        else:
            return []
    except sqlite3.Error:
        return None
    finally:
        conn.close()
