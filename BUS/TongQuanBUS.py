from DAL.DALTongQuan import DALTongQuan

class TongQuanBUS:
    def __init__(self):
        self.dal = DALTongQuan()

    def DemNguoiDung(self) -> int:
        return self.dal.DemNguoiDung()

    def DemDanhGiaHeThong(self) -> int:
        return self.dal.DemDanhGiaHeThong()

    def DemDanhGiaDiaDiem(self) -> int:
        return self.dal.DemDanhGiaDiaDiem()

    def DemDiaDiem(self) -> int:
        return self.dal.DemDiaDiem()

    def DemSuKien(self) -> int:
        return self.dal.DemSuKien()

    def ThongKeNguoiDungTheoNgay(self) -> list:
        return self.dal.ThongKeNguoiDungTheoNgay()

    def ThongKeNguoiDungTheoThang(self) -> list:
        return self.dal.ThongKeNguoiDungTheoThang()

    def ThongKeNguoiDungTheoQuy(self) -> list:
        return self.dal.ThongKeNguoiDungTheoQuy()

    def ThongKeNguoiDungTheoNam(self) -> list:
        return self.dal.ThongKeNguoiDungTheoNam()

    def ThongKeDiaDiemTheoLoai(self) -> list:
        return self.dal.ThongKeDiaDiemTheoLoai()