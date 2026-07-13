import sqlite3


class Database:

    def __init__(self, db_name):
        self.connection = sqlite3.connect(db_name)
        self.cursor = self.connection.cursor()

    def create_table(self):

        query = """
        CREATE TABLE IF NOT EXISTS system_monitor (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            timestamp TEXT,

            cpu REAL

        )
        """

        self.cursor.execute(query)

        self.connection.commit()

    def insert_cpu(self, timestamp, cpu):

        query = """
        INSERT INTO system_monitor(timestamp,cpu)

        VALUES (?,?)
        """

        self.cursor.execute(query, (timestamp, cpu))

        self.connection.commit()

    def close(self):
        self.connection.close()