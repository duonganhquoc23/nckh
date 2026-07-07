import sqlite3
from Entity.DiaDiem import DiaDiem

class DALtimKiem:
    def __init__(self):
        self.connStr = "CSDL.db"

    def GetAllDiaDiem(self) -> list:
        listDiaDiem = []
        with sqlite3.connect(self.connStr, timeout=10) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            query = """SELECT TenDiaDiem, HinhAnh, DiaChiChiTiet, GiaNguoiLon, GiaTreEm, 
                              TrangThai, MoTa, ThoiGian, ViDo, KinhDo FROM DiaDiem"""
            cursor.execute(query)
            
            for reader in cursor.fetchall():
                imgData = reader["HinhAnh"] if reader["HinhAnh"] else ""
                if imgData.upper() == "NULL": imgData = ""

                trangThaiHienThi = str(reader["TrangThai"])
                if trangThaiHienThi == "1": trangThaiHienThi = "Đang hoạt động"
                elif trangThaiHienThi == "0": trangThaiHienThi = "Tạm đóng cửa"

                d = DiaDiem()
                d.TenDiaDiem = reader["TenDiaDiem"]
                d.HinhAnh = imgData
                d.DiaChiChiTiet = reader["DiaChiChiTiet"]
                d.GiaNguoiLon = float(reader["GiaNguoiLon"]) if reader["GiaNguoiLon"] is not None else 0.0
                d.GiaTreEm = float(reader["GiaTreEm"]) if reader["GiaTreEm"] is not None else 0.0
                d.TrangThai = trangThaiHienThi
                d.MoTa = reader["MoTa"]
                d.ThoiGianMoCua = reader["ThoiGian"]
                d.ViDo = float(reader["ViDo"]) if reader["ViDo"] is not None else 0.0
                d.KinhDo = float(reader["KinhDo"]) if reader["KinhDo"] is not None else 0.0
                listDiaDiem.append(d)
                
        return listDiaDiem