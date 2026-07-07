import sqlite3

class DALSQLite:
    conn_str = "CSDL.db"
    
    def GetConnection(self):
        conn = sqlite3.connect(self.conn_str, timeout=10)
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.row_factory = sqlite3.Row
        return conn