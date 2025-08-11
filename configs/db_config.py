# configs/db_config.py
DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "dbname": "fraud_db",
    "user": "fraud_user",
    "password": "fraud_pass"
}

# Example queries
QUERIES = {
    "get_transactions": "SELECT * FROM transactions LIMIT 5;",
    "get_users": "SELECT * FROM users LIMIT 5;",
    "get_flags": "SELECT * FROM fraud_flags LIMIT 5;"
}
