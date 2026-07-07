import sqlite3
from DAL.DALSQLite import DALSQLite

class DALDangNhap:
    def __init__(self):
        self.db = DALSQLite()

    def KiemTraDangNhap(self, tenDangNhap: str, matKhau: str) -> bool:
        with self.db.GetConnection() as conn:
            cursor = conn.cursor()
            sql = "SELECT COUNT(*) FROM NguoiDung WHERE TenDangNhap = ? AND MatKhau = ?"
            cursor.execute(sql, (tenDangNhap, matKhau))
            return cursor.fetchone()[0] > 0