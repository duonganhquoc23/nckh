import sqlite3
from Entity.DiaDiem import DiaDiem
from Entity.DiaDiemMap import DiaDiemMap

class DALDiaDiem:
    def __init__(self):
        self.strConn = "CSDL.db"

    def LayDiaDiemTheoMa(self, maDiaDiem: int) -> DiaDiem:
        with sqlite3.connect(self.strConn, timeout=10) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM DiaDiem WHERE MaDiaDiem = ?", (maDiaDiem,))
            row = cursor.fetchone()
            if row:
                d = DiaDiem()
                d.MaDiaDiem = row["MaDiaDiem"]
                d.TenDiaDiem = row["TenDiaDiem"]
                d.LoaiDiaDiem = row["LoaiDiaDiem"]
                return d
        return None

    def LayDiaDiemMap(self, ds: list) -> list:
        ketQua = []
        if not ds: return ketQua
        ids = ",".join(map(str, ds))
        sql = f"SELECT TenDiaDiem, ViDo, KinhDo FROM DiaDiem WHERE MaDiaDiem IN ({ids})"
        
        with sqlite3.connect(self.strConn, timeout=10) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute(sql)
            for row in cursor.fetchall():
                d = DiaDiemMap()
                d.Ten = row["TenDiaDiem"]
                d.ViDo = float(row["ViDo"])
                d.KinhDo = float(row["KinhDo"])
                ketQua.append(d)
        return ketQua

    def LayDiaDiemTheoDanhSach(self, ds: list) -> list:
        if not ds: return []
        ids = ",".join(map(str, ds))
        sql = f"SELECT * FROM DiaDiem WHERE MaDiaDiem IN ({ids})"
        with sqlite3.connect(self.strConn, timeout=10) as conn:
            conn.row_factory = sqlite3.Row
            return [dict(row) for row in conn.cursor().execute(sql).fetchall()]

    def LayTenDiaDiem(self, maDiaDiem: int) -> str:
        with sqlite3.connect(self.strConn, timeout=10) as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT TenDiaDiem FROM DiaDiem WHERE MaDiaDiem=?", (maDiaDiem,))
            row = cursor.fetchone()
            return row[0] if row else ""

    def LayDanhSachDiaDiemTheoLoai(self, loaiDiaDiem: str) -> list:
        sql = "SELECT MaDiaDiem, TenDiaDiem, HinhAnh FROM DiaDiem WHERE LoaiDiaDiem = ? AND TrangThai = '1'"
        with sqlite3.connect(self.strConn, timeout=10) as conn:
            conn.row_factory = sqlite3.Row
            try:
                return [dict(row) for row in conn.cursor().execute(sql, (loaiDiaDiem,)).fetchall()]
            except Exception as ex:
                print("Lỗi truy vấn SQLite:", ex)
                return []