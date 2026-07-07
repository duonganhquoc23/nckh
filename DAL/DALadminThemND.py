import sqlite3

class DALadminThemND:
    def __init__(self):
        self.connectionString = "CSDL.db"

    def get_connection(self):
        conn = sqlite3.connect(self.connectionString, timeout=10)
        conn.execute("PRAGMA journal_mode=WAL;")
        return conn

    def ThemNguoiDung(self, tenDangNhap: str, matKhau: str) -> bool:
        with self.get_connection() as conn:
            try:
                cursor = conn.cursor()
                query = "INSERT INTO NguoiDung (TenDangNhap, MatKhau) VALUES (?, ?)"
                cursor.execute(query, (tenDangNhap, matKhau))
                conn.commit()
                return cursor.rowcount > 0
            except Exception as ex:
                print("Lỗi kết nối hoặc thực thi CSDL: ", ex)
                return False

    def KiemTraKetNoi(self) -> bool:
        try:
            with self.get_connection():
                return True
        except:
            return False