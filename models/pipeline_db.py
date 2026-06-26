import sqlite3
import json
from datetime import datetime

DB_PATH = "pipeline.db"

class PipelineDB:
    def __init__(self):
        self.db_path = DB_PATH
        self._init_db()

    def _connect(self):
        return sqlite3.connect(self.db_path)

    def _init_db(self):
        conn = self._connect()
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS deals (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                stage TEXT NOT NULL,
                value REAL NOT NULL,
                rep_name TEXT NOT NULL,
                date_created TEXT NOT NULL,
                date_closed TEXT
            )
        """)
        conn.commit()
        conn.close()

    def add_deal(self, deal):
        conn = self._connect()
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO deals (name, stage, value, rep_name, date_created, date_closed)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (deal.name, deal.stage, deal.value, deal.rep_name,
              deal.date_created, deal.date_closed))
        conn.commit()
        conn.close()

    def get_all_deals(self):
        conn = self._connect()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM deals ORDER BY id DESC")
        rows = cursor.fetchall()
        conn.close()
        return [{"id": r[0], "name": r[1], "stage": r[2], "value": r[3],
                 "rep_name": r[4], "date_created": r[5], "date_closed": r[6]} for r in rows]

    def get_deals_by_rep(self, rep_name):
        conn = self._connect()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM deals WHERE rep_name=?", (rep_name,))
        rows = cursor.fetchall()
        conn.close()
        return [{"id": r[0], "name": r[1], "stage": r[2], "value": r[3],
                 "rep_name": r[4], "date_created": r[5], "date_closed": r[6]} for r in rows]

    def delete_deal(self, deal_id):
        conn = self._connect()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM deals WHERE id=?", (deal_id,))
        conn.commit()
        conn.close()

    def get_all_reps(self):
        conn = self._connect()
        cursor = conn.cursor()
        cursor.execute("SELECT DISTINCT rep_name FROM deals")
        rows = cursor.fetchall()
        conn.close()
        return [r[0] for r in rows]