import sqlite3
from Entity.DiaDiem import DiaDiem

class DALNganSach:
    def __init__(self):
        self.connStr = "CSDL.db"

    def GetMaKeHoachTheoNguoiDung(self, maNguoiDung: int) -> int:
        with sqlite3.connect(self.connStr, timeout=10) as conn:
            cursor = conn.cursor()
            sql = "SELECT MaKeHoach FROM BangKeHoach WHERE MaNguoiDung = ? ORDER BY MaKeHoach DESC LIMIT 1"
            cursor.execute(sql, (maNguoiDung,))
            row = cursor.fetchone()
            return int(row[0]) if row else 0

    def GetDiaDiemTheoKeHoach(self, maKeHoach: int) -> list:
        ds = []
        with sqlite3.connect(self.connStr, timeout=10) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            sql = """
                SELECT d.*
                FROM DiaDiem d
                INNER JOIN ChiTietKeHoach ct ON d.MaDiaDiem = ct.MaDiaDiem
                WHERE ct.MaKeHoach = ?"""
            cursor.execute(sql, (maKeHoach,))
            for rd in cursor.fetchall():
                d = DiaDiem()
                d.TenDiaDiem = rd["TenDiaDiem"]
                d.MaDiaDiem = rd["MaDiaDiem"]
                d.GiaNguoiLon = float(rd["GiaNguoiLon"]) if rd["GiaNguoiLon"] is not None else 0.0
                d.GiaTreEm = float(rd["GiaTreEm"]) if rd["GiaTreEm"] is not None else 0.0
                ds.append(d)
        return ds

    def CapNhatChiTietNganSach(self, maKeHoach: int, ds: list, thanhTienTungDiem: list):
        with sqlite3.connect(self.connStr, timeout=10) as conn:
            cursor = conn.cursor()
            try:
                # Xóa dữ liệu cũ
                cursor.execute("DELETE FROM NganSach WHERE MaKeHoach = ?", (maKeHoach,))
                # Chèn dữ liệu mới
                sql = "INSERT INTO NganSach (MaKeHoach, MaDiaDiem, TongTien) VALUES (?, ?, ?)"
                for i in range(len(ds)):
                    cursor.execute(sql, (maKeHoach, ds[i].MaDiaDiem, float(thanhTienTungDiem[i])))
                conn.commit()
            except Exception as ex:
                conn.rollback()
                raise ex

    def LuuNganSach(self, maKeHoach: int, maDiaDiem: int, tongTien: float):
        with sqlite3.connect(self.connStr, timeout=10) as conn:
            sql = "REPLACE INTO NganSach (MaKeHoach, MaDiaDiem, TongTien) VALUES (?, ?, ?)"
            conn.execute(sql, (maKeHoach, maDiaDiem, tongTien))
            conn.commit()