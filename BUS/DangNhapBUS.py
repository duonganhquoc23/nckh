from DAL.DALDangNhap import DALDangNhap

class DangNhapBUS:
    def __init__(self):
        self.dal = DALDangNhap()

    def DangNhap(self, tenDangNhap: str, matKhau: str) -> bool:
        return self.dal.KiemTraDangNhap(tenDangNhap, matKhau)