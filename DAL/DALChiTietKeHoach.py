import sqlite3
from Entity.LichTrinhItem import LichTrinhItem

class DALChiTietKeHoach:
    def ThemChiTietKeHoach(self, maKH: int, dsMoi: list, conn):
        cursor = conn.cursor()
        cursor.execute("DELETE FROM ChiTietKeHoach WHERE MaKeHoach = ?", (maKH,))
        sqlThem = "INSERT INTO ChiTietKeHoach (MaKeHoach, MaDiaDiem, ThuTu, Buoi, Ngay) VALUES (?, ?, ?, ?, ?)"
        for item in dsMoi:
            cursor.execute(sqlThem, (maKH, item.MaDiaDiem, item.ThuTu, item.Buoi, item.Ngay))

    def LayTheoKeHoach(self, maKeHoach: int) -> list:
        ds = []
        connStr = "CSDL.db"
        with sqlite3.connect(connStr, timeout=10) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            sql = """SELECT c.*, d.TenDiaDiem, d.ViDo, d.KinhDo, d.DiaChiChiTiet, d.LoaiDiaDiem 
                     FROM ChiTietKeHoach c 
                     JOIN DiaDiem d ON c.MaDiaDiem = d.MaDiaDiem 
                     WHERE c.MaKeHoach = ?"""
            cursor.execute(sql, (maKeHoach,))
            for rd in cursor.fetchall():
                item = LichTrinhItem()
                item.MaDiaDiem = rd["MaDiaDiem"]
                item.ThuTu = rd["ThuTu"]
                item.Ngay = rd["Ngay"]
                item.Buoi = rd["Buoi"]
                item.TenDiaDiem = rd["TenDiaDiem"]
                item.ViDo = float(rd["ViDo"])
                item.KinhDo = float(rd["KinhDo"])
                item.DiaChiChiTiet = rd["DiaChiChiTiet"]
                item.LoaiDiaDiem = rd["LoaiDiaDiem"]
                ds.append(item)
        return ds