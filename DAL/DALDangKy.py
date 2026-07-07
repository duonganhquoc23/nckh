import sqlite3
from datetime import datetime
from DAL.DALSQLite import DALSQLite

class DALDangKy:
    def __init__(self):
        self.db = DALSQLite()

    def ThemNguoiDung(self, tenDangNhap: str, sdt: str, email: str, matKhau: str) -> bool:
        with self.db.GetConnection() as conn:
            sql = """INSERT INTO NguoiDung (TenDangNhap, SDT, Email, MatKhau, NgayTao)
                     VALUES (?, ?, ?, ?, ?)"""
            cursor = conn.cursor()
            cursor.execute(sql, (tenDangNhap, sdt, email, matKhau, datetime.now().strftime("%Y-%m-%d")))
            conn.commit()
            return cursor.rowcount > 0

    def KiemTraEmailDaTonTai(self, email: str) -> bool:
        with self.db.GetConnection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM NguoiDung WHERE Email = ?", (email,))
            return cursor.fetchone()[0] > 0

    def KiemTraSDTDaTonTai(self, sdt: str) -> bool:
        with self.db.GetConnection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM NguoiDung WHERE SDT = ?", (sdt,))
            return cursor.fetchone()[0] > 0