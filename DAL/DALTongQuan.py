import sqlite3
from DAL.DALSQLite import DALSQLite

class DALTongQuan:
    def __init__(self):
        self.db = DALSQLite()

    def DemNguoiDung(self) -> int:
        with self.db.GetConnection() as conn:
            return conn.cursor().execute("SELECT COUNT(*) FROM NguoiDung").fetchone()[0]

    def DemDanhGiaHeThong(self) -> int:
        with self.db.GetConnection() as conn:
            return conn.cursor().execute("SELECT COUNT(*) FROM DanhGiaHeThong").fetchone()[0]

    def DemDiaDiem(self) -> int:
        with self.db.GetConnection() as conn:
            return conn.cursor().execute("SELECT COUNT(*) FROM DiaDiem").fetchone()[0]

    def DemSuKien(self) -> int:
        with self.db.GetConnection() as conn:
            return conn.cursor().execute("SELECT COUNT(*) FROM TrangChu").fetchone()[0]

    def DemDanhGiaDiaDiem(self) -> int:
        with self.db.GetConnection() as conn:
            return conn.cursor().execute("SELECT COUNT(*) FROM DanhGiaDiaDiem").fetchone()[0]

    # Các hàm trả về List[dict] (thay cho DataTable)
    def ThongKeNguoiDungTheoNgay(self) -> list:
        with self.db.GetConnection() as conn:
            sql = "SELECT NgayTao AS ThoiGian, COUNT(*) AS SoLuong FROM NguoiDung GROUP BY NgayTao ORDER BY NgayTao"
            return [dict(row) for row in conn.cursor().execute(sql).fetchall()]

    def ThongKeNguoiDungTheoThang(self) -> list:
        with self.db.GetConnection() as conn:
            sql = "SELECT strftime('%m/%Y', NgayTao) AS ThoiGian, COUNT(*) AS SoLuong FROM NguoiDung GROUP BY strftime('%m/%Y', NgayTao) ORDER BY NgayTao"
            return [dict(row) for row in conn.cursor().execute(sql).fetchall()]

    def ThongKeNguoiDungTheoQuy(self) -> list:
        with self.db.GetConnection() as conn:
            sql = """
                SELECT
                CASE
                    WHEN CAST(strftime('%m', NgayTao) AS INTEGER) BETWEEN 1 AND 3 THEN 'Q1'
                    WHEN CAST(strftime('%m', NgayTao) AS INTEGER) BETWEEN 4 AND 6 THEN 'Q2'
                    WHEN CAST(strftime('%m', NgayTao) AS INTEGER) BETWEEN 7 AND 9 THEN 'Q3'
                    ELSE 'Q4'
                END AS ThoiGian,
                COUNT(*) AS SoLuong
                FROM NguoiDung
                GROUP BY ThoiGian
            """
            return [dict(row) for row in conn.cursor().execute(sql).fetchall()]

    def ThongKeNguoiDungTheoNam(self) -> list:
        with self.db.GetConnection() as conn:
            sql = "SELECT strftime('%Y', NgayTao) AS ThoiGian, COUNT(*) AS SoLuong FROM NguoiDung GROUP BY strftime('%Y', NgayTao)"
            return [dict(row) for row in conn.cursor().execute(sql).fetchall()]

    def ThongKeDiaDiemTheoLoai(self) -> list:
        with self.db.GetConnection() as conn:
            sql = "SELECT LoaiDiaDiem, COUNT(*) AS SoLuong FROM DiaDiem GROUP BY LoaiDiaDiem"
            return [dict(row) for row in conn.cursor().execute(sql).fetchall()]