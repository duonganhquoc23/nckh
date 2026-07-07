# Session.py
class Session:
    MaNguoiDung = -1
    TenDangNhap = ""
    DaDangNhap = False

    @classmethod
    def DangXuat(cls):
        cls.MaNguoiDung = -1
        cls.TenDangNhap = ""
        cls.DaDangNhap = False