import sqlite3

class DALDiaDiemSQLite:
    strConn = "CSDL.db"
    
    def GetConnection(self):
        conn = sqlite3.connect(self.strConn, timeout=10)
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.row_factory = sqlite3.Row
        return conn