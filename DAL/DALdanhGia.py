import sqlite3
from Entity.DanhGiaDiaDiemTemp import DanhGiaDiaDiemTemp

class DALdanhGia:
    def __init__(self):
        self.connectionString = "CSDL.db"

    def GetDanhSachDiaDiem(self, maKeHoach: int) -> list:
        # Trả về List[dict] thay vì DataTable
        with sqlite3.connect(self.connectionString, timeout=10) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            query = """
                SELECT DISTINCT ct.MaDiaDiem, d.TenDiaDiem
                FROM ChiTietKeHoach ct
                INNER JOIN DiaDiem d ON ct.MaDiaDiem = d.MaDiaDiem
                WHERE ct.MaKeHoach = ?"""
            cursor.execute(query, (maKeHoach,))
            return [dict(row) for row in cursor.fetchall()]

    def ThemDanhGia(self, maNguoiDung: int, saoHeThong: int, dsDiaDiem: list, ngayDanhGia: str):
        with sqlite3.connect(self.connectionString, timeout=10) as conn:
            try:
                cursor = conn.cursor()
                # 1. Lưu đánh giá Hệ Thống
                if saoHeThong > 0:
                    queryHeThong = "INSERT INTO DanhGiaHeThong (MaNguoiDung, SoSao, NgayDanhGia) VALUES (?, ?, ?)"
                    cursor.execute(queryHeThong, (maNguoiDung, saoHeThong, ngayDanhGia))

                # 2. Lưu danh sách đánh giá Địa Điểm
                if dsDiaDiem and len(dsDiaDiem) > 0:
                    queryDiaDiem = """INSERT INTO DanhGiaDiaDiem (MaDiaDiem, NoiDungDanhGia, HinhAnh, MaNguoiDung, SoSao) 
                                      VALUES (?, ?, ?, ?, ?)"""
                    for item in dsDiaDiem:
                        cursor.execute(queryDiaDiem, (item.MaDiaDiem, item.NoiDung, item.HinhAnh, maNguoiDung, item.SoSao))
                conn.commit()
            except Exception as ex:
                conn.rollback()
                raise ex