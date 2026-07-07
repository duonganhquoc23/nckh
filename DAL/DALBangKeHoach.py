import sqlite3
from datetime import datetime
from Entity.BangKeHoach import BangKeHoach

class DALBangKeHoach:
    connStr = "CSDL.db"

    class QuyDinhGia:
        TyLeGiamGiaHue = 0.1

    def _chuyen_doi_ngay(self, obj) -> datetime:
        if not obj: return datetime.today()
        try:
            return datetime.fromisoformat(str(obj))
        except ValueError:
            return datetime.today()

    def LayKeHoachMoiNhat(self, maNguoiDung: int) -> BangKeHoach:
        with sqlite3.connect(self.connStr, timeout=10) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM BangKeHoach WHERE MaNguoiDung = ? AND TrangThai = 0 ORDER BY MaKeHoach DESC LIMIT 1", (maNguoiDung,))
            row = cursor.fetchone()
            if row:
                kh = BangKeHoach()
                kh.MaKeHoach = row["MaKeHoach"]
                kh.MaNguoiDung = row["MaNguoiDung"]
                kh.NgayBatDau = self._chuyen_doi_ngay(row["NgayBatDau"])
                kh.NgayKetThuc = self._chuyen_doi_ngay(row["NgayKetThuc"])
                kh.SoLuongNguoiLon = row["SoLuongNguoiLon"]
                kh.SoLuongTreEm = row["SoLuongTreEm"]
                kh.SLNguoiLon_Hue = row["SLNguoiLon_Hue"]
                kh.SLTreEm_Hue = row["SLTreEm_Hue"]
                kh.TrangThai = row["TrangThai"] if row["TrangThai"] is not None else 0
                return kh
        return None

    def LayTheoNguoiDung(self, maNguoiDung: int) -> list:
        ds = []
        with sqlite3.connect(self.connStr, timeout=10) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM BangKeHoach WHERE MaNguoiDung = ? ORDER BY MaKeHoach DESC", (maNguoiDung,))
            for row in cursor.fetchall():
                kh = BangKeHoach()
                kh.MaKeHoach = row["MaKeHoach"]
                kh.MaNguoiDung = row["MaNguoiDung"]
                kh.SoLuongNguoiLon = row["SoLuongNguoiLon"] if row["SoLuongNguoiLon"] else 0
                kh.SoLuongTreEm = row["SoLuongTreEm"]
                kh.NganSach = float(row["NganSach"])
                kh.NgayBatDau = self._chuyen_doi_ngay(row["NgayBatDau"])
                kh.NgayKetThuc = self._chuyen_doi_ngay(row["NgayKetThuc"])
                ds.append(kh)
        return ds

    def ThemKeHoach(self, kh: BangKeHoach, conn=None) -> int:
        sql = """INSERT INTO BangKeHoach (MaNguoiDung, NgayBatDau, NgayKetThuc, NganSach, SoLuongNguoiLon, SoLuongTreEm, SLNguoiLon_Hue, SLTreEm_Hue, ViDoNguoiDung, KinhDoNguoiDung)
                 VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)"""
        params = (kh.MaNguoiDung, kh.NgayBatDau.strftime("%Y-%m-%d"), kh.NgayKetThuc.strftime("%Y-%m-%d"), kh.NganSach, kh.SoLuongNguoiLon, kh.SoLuongTreEm, kh.SLNguoiLon_Hue, kh.SLTreEm_Hue, kh.ViDoNguoiDung, kh.KinhDoNguoiDung)
        
        if conn:
            cursor = conn.cursor()
            cursor.execute(sql, params)
            return cursor.lastrowid
        else:
            with sqlite3.connect(self.connStr, timeout=10) as c:
                cursor = c.cursor()
                cursor.execute(sql, params)
                c.commit()
                return cursor.lastrowid

    def CapNhatThongTin(self, maKeHoach: int, nganSach: float, nguoiLon: int, treEm: int):
        with sqlite3.connect(self.connStr, timeout=10) as conn:
            conn.execute("UPDATE BangKeHoach SET NganSach=?, SoLuongNguoiLon=?, SoLuongTreEm=? WHERE MaKeHoach=?", (nganSach, nguoiLon, treEm, maKeHoach))
            conn.commit()

    def TinhNganSach(self, nguoiLon: int, treEm: int, nguoiLonHue: int, treEmHue: int, donGiaLon: float, donGiaTreEm: float) -> float:
        giaNguoiThuong = ((nguoiLon - nguoiLonHue) * donGiaLon) + ((treEm - treEmHue) * donGiaTreEm)
        giaNguoiHue = ((nguoiLonHue * donGiaLon) + (treEmHue * donGiaTreEm)) * (1 - self.QuyDinhGia.TyLeGiamGiaHue)
        return giaNguoiThuong + giaNguoiHue

    def CapNhatTrangThai(self, maKeHoach: int, trangThaiMoi: int):
        with sqlite3.connect(self.connStr, timeout=10) as conn:
            conn.execute("UPDATE BangKeHoach SET TrangThai = ? WHERE MaKeHoach = ?", (trangThaiMoi, maKeHoach))
            conn.commit()