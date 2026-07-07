import sqlite3
from Entity.SuKien import SuKien
from datetime import datetime

class SuKienDAL:
    def __init__(self):
        self.connStr = "CSDL.db"

    def ThemSuKien(self, sk: SuKien):
        with sqlite3.connect(self.connStr, timeout=10) as conn:
            sql = "INSERT INTO TrangChu (TieuDe, DiaDiem, NgayDang, HinhAnh) VALUES (?, ?, ?, ?)"
            conn.execute(sql, (sk.TenSuKien, sk.DiaDiem, sk.NgayDienRa.strftime("%Y-%m-%d"), sk.HinhAnh))
            conn.commit()

    def LaySuKienMoiNhat(self) -> SuKien:
        with sqlite3.connect(self.connStr, timeout=10) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            sql = "SELECT * FROM TrangChu ORDER BY MaNoiDung DESC LIMIT 1"
            cursor.execute(sql)
            row = cursor.fetchone()
            if row:
                sk = SuKien()
                sk.MaSuKien = row["MaNoiDung"]
                sk.TenSuKien = row["TieuDe"]
                sk.DiaDiem = row["DiaDiem"]
                try:
                    sk.NgayDienRa = datetime.fromisoformat(str(row["NgayDang"]))
                except ValueError:
                    sk.NgayDienRa = datetime.today()
                sk.HinhAnh = row["HinhAnh"]
                return sk
        return None