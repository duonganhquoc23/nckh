from PyQt6.QtWidgets import QWidget, QTableWidget, QTableWidgetItem, QMessageBox
from DAL.DALNganSach import DALNganSach
from DAL.DALBangKeHoach import DALBangKeHoach
from Session import Session # Bạn cần 1 class chứa biến tĩnh Session 

class NganSach(QWidget):
    def __init__(self):
        super().__init__()
        # uic.loadUi("NganSach.ui", self)
        
        self.dal = DALNganSach()
        if not Session.DaDangNhap:
            QMessageBox.warning(self, "Lỗi", "Vui lòng đăng nhập")
            return
            
        self.maKeHoach = self.dal.GetMaKeHoachTheoNguoiDung(Session.MaNguoiDung)
        self.dsDiaDiem = self.dal.GetDiaDiemTheoKeHoach(self.maKeHoach)
        
        self.CauHinhBang()
        self.NganSach_Load()

    def CauHinhBang(self):
        # Thiết lập cột như C#
        if not hasattr(self, 'dgvChiTiet'): return
        self.dgvChiTiet.setColumnCount(8)
        self.dgvChiTiet.setHorizontalHeaderLabels(["STT", "Địa Điểm", "Giá Vé NL", "Giá Vé TE", "SL Người Lớn", "SL Trẻ Em", "Giảm Giá 10% (Huế)", "Thành Tiền"])

    def NganSach_Load(self):
        if self.maKeHoach <= 0:
            QMessageBox.warning(self, "Lỗi", "Bạn chưa có kế hoạch nào. Vui lòng tạo kế hoạch mới!")
            return
            
        kh = DALBangKeHoach().LayBangKeHoach(self.maKeHoach)
        if kh:
            self.TinhToanVaHienThi(kh)
            
    def TinhToanVaHienThi(self, kh):
        if not self.dsDiaDiem or not kh: return
        
        dsCoGia = [dd for dd in self.dsDiaDiem if dd.GiaNguoiLon > 0 or dd.GiaTreEm > 0]
        self.dgvChiTiet.setRowCount(len(dsCoGia))
        
        tongChiPhi = 0
        for i, dd in enumerate(dsCoGia):
            # Tính toán
            thanhTien = ((kh.SoLuongNguoiLon - kh.SLNguoiLon_Hue) * dd.GiaNguoiLon) + \
                        ((kh.SoLuongTreEm - kh.SLTreEm_Hue) * dd.GiaTreEm) + \
                        (kh.SLNguoiLon_Hue * dd.GiaNguoiLon * 0.9) + \
                        (kh.SLTreEm_Hue * dd.GiaTreEm * 0.9)
                        
            giamGia = (kh.SLNguoiLon_Hue * dd.GiaNguoiLon * 0.1) + \
                      (kh.SLTreEm_Hue * dd.GiaTreEm * 0.1)
                      
            self.dal.LuuNganSach(kh.MaKeHoach, dd.MaDiaDiem, thanhTien)
            
            # Đẩy vào Table
            self.dgvChiTiet.setItem(i, 0, QTableWidgetItem(str(i+1)))
            self.dgvChiTiet.setItem(i, 1, QTableWidgetItem(dd.TenDiaDiem))
            self.dgvChiTiet.setItem(i, 2, QTableWidgetItem(f"{dd.GiaNguoiLon:,.0f}"))
            self.dgvChiTiet.setItem(i, 3, QTableWidgetItem(f"{dd.GiaTreEm:,.0f}"))
            self.dgvChiTiet.setItem(i, 4, QTableWidgetItem(str(kh.SoLuongNguoiLon)))
            self.dgvChiTiet.setItem(i, 5, QTableWidgetItem(str(kh.SoLuongTreEm)))
            self.dgvChiTiet.setItem(i, 6, QTableWidgetItem(f"{giamGia:,.0f}"))
            self.dgvChiTiet.setItem(i, 7, QTableWidgetItem(f"{thanhTien:,.0f}"))
            
            tongChiPhi += thanhTien
            
        if hasattr(self, 'lblTongTien'):
            self.lblTongTien.setText(f"{tongChiPhi:,.0f} đ")