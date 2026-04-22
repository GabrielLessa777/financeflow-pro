import sqlite3
import pandas as pd
from datetime import datetime

class LocalDB:
    def __init__(self, db_name="finance_flow.db"):
        self.db_name = db_name
        self._create_tables()

    def _get_connection(self):
        return sqlite3.connect(self.db_name)

    def _create_tables(self):
        with self._get_connection() as conn:
            cursor = conn.cursor()
            # Tabela de Transações unificadas
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS transactions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    date TEXT,
                    description TEXT,
                    amount REAL,
                    category TEXT,
                    source TEXT,
                    is_income INTEGER
                )
            """)
            # Tabela para Metas e Financiamentos
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS goals (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT,
                    total_value REAL,
                    paid_installments INTEGER,
                    total_installments INTEGER
                )
            """)
            conn.commit()

    def insert_transaction(self, date, desc, amount, cat, source, is_income=0):
        with self._get_connection() as conn:
            query = "INSERT INTO transactions (date, description, amount, category, source, is_income) VALUES (?, ?, ?, ?, ?, ?)"
            conn.execute(query, (date, desc, amount, cat, source, is_income))
            conn.commit()

    def get_all_transactions(self):
        with self._get_connection() as conn:
            return pd.read_sql_query("SELECT * FROM transactions ORDER BY date DESC", conn)