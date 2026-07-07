import sqlite3

class DALTrangChu:
    def __init__(self):
        self.connStr = "CSDL.db"

    def LayDuLieuTrangChu(self) -> list:
        with sqlite3.connect(self.connStr, timeout=10) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            # FIX: Sửa NgayDienRa thành NgayDang
            sql = """SELECT * FROM TrangChu 
                     WHERE date(NgayDang) >= date('now') 
                     ORDER BY date(NgayDang) ASC LIMIT 1"""
            return [dict(row) for row in cursor.execute(sql).fetchall()]

    def LayTop5DiaDiemNoiBat(self) -> list:
        with sqlite3.connect(self.connStr, timeout=10) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            sql = """
                SELECT d.MaDiaDiem, d.TenDiaDiem, d.HinhAnh,
                       AVG(g.SoSao) AS DiemTB, COUNT(g.SoSao) AS LuotDanhGia
                FROM DiaDiem d
                INNER JOIN DanhGiaDiaDiem g ON d.MaDiaDiem = g.MaDiaDiem
                GROUP BY d.MaDiaDiem, d.TenDiaDiem, d.HinhAnh
                ORDER BY DiemTB DESC, LuotDanhGia DESC LIMIT 5"""
            return [dict(row) for row in cursor.execute(sql).fetchall()]