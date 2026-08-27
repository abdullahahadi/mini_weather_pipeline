import sqlite3
from datetime import datetime, timedelta


class TemperatureDB:

    def __init__(self, db_path="temperature.db"):
        self.db_path = db_path

    def _get_connection(self):
        """Get a database connection"""
        return sqlite3.connect(self.db_path)

    def create_table(self):
        """Create the temperatures table if it doesn't exits"""
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS temperatures (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                latitude FLOAT NOT NULL,
                longitude FLOAT NOT NULL,
                timezone TEXT NOT NULL,
                date TEXT NOT NULL,
                temperature FLOAT
                )
            """)
        conn.commit()

    def insert_data(self, tuple_list):
        """Insert multiple temperature records"""
        if not tuple_list:
            return
        with self._get_connection() as conn:
            cursor = conn.cursor()
            try:
                cursor.executemany(
                    "INSERT INTO temperatures (latitude, longitude, timezone, date, temperature) VALUES (?, ?, ?, ?, ?)",
                    tuple_list,
                )
                conn.commit()
                print(f"Inserted {cursor.rowcount} records")
            except sqlite3.Error as e:
                conn.rollback()
                print(f"Error inserting data: {e}")
                raise


    def get_last_7_days(self):
        """Get temperature from last 7 days"""
        today = datetime.now().date()
        start_date = today - timedelta(days=7)
        end_date = today - timedelta(days=1)

        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT * FROM temperatures
                WHERE date >= ? AND date <= ?
                ORDER BY date
            """, (start_date, end_date))
            return cursor.fetchall()

        
    def get_future_7_days(self):
        """Get temperatures for the next 7 days"""
        today = datetime.now().date()
        start_date = today
        end_date = (today + timedelta(days=7))
        
        with self._get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT * FROM temperatures
                WHERE date >= ? AND date <= ?
                ORDER BY date
            """, (start_date, end_date))
            return cursor.fetchall()


# Usage
db = TemperatureDB()
db.create_table()
