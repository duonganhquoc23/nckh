from DAL.DALDangKy import DALDangKy

class DangKyBUS:
    def __init__(self):
        self.dal = DALDangKy()

    def ThemNguoiDung(self, tenDangNhap: str, sdt: str, email: str, matKhau: str) -> bool:
        return self.dal.ThemNguoiDung(tenDangNhap, sdt, email, matKhau)