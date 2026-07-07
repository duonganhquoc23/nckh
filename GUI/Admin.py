import sys
from PyQt6.QtWidgets import QWidget, QFileDialog, QMessageBox
from PyQt6.QtGui import QPixmap
from PyQt6 import uic
from DAL.SuKienDAL import SuKienDAL
from Entity.SuKien import SuKien
from Session import Session

class Admin(QWidget):
    def __init__(self, main_window=None):
        super().__init__()
        self.main_window = main_window
        # try:
        #     uic.loadUi("GUI/Admin.ui", self)
        # except: pass
        self.duongDanAnhTam = ""
        self.InitEvents()

    def InitEvents(self):
        if hasattr(self, 'btnThemAnh'):
            self.btnThemAnh.clicked.connect(self.btnThemAnh_Click)
        if hasattr(self, 'btnLuuSuKien'):
            self.btnLuuSuKien.clicked.connect(self.btnLuuSuKien_Click)
        if hasattr(self, 'btnDangXuat'):
            self.btnDangXuat.clicked.connect(self.btnDangXuat_Click)

    def btnThemAnh_Click(self):
        fileName, _ = QFileDialog.getOpenFileName(self, "Chọn hình ảnh", "", "Image Files (*.jpg *.jpeg *.png *.bmp)")
        if fileName:
            self.duongDanAnhTam = fileName
            pixmap = QPixmap(self.duongDanAnhTam)
            self.picAnhSK.setPixmap(pixmap)
            self.picAnhSK.setScaledContents(True)
            QMessageBox.information(self, "Thông báo", "Đã chọn ảnh thành công!")

    def btnLuuSuKien_Click(self):
        if not hasattr(self, 'txtTenSuKien') or not self.txtTenSuKien.text().strip():
            QMessageBox.warning(self, "Cảnh báo", "Vui lòng nhập tên sự kiện!")
            return

        sk = SuKien()
        sk.TenSuKien = self.txtTenSuKien.text().strip()
        sk.DiaDiem = self.txtDiaDiem.text().strip()
        sk.NgayDienRa = self.dtpNgaySuKien.dateTime().toPyDateTime()
        sk.HinhAnh = self.duongDanAnhTam

        dal = SuKienDAL()
        dal.ThemSuKien(sk)
        QMessageBox.information(self, "Thông báo", "Lưu vào CSDL thành công!")

    def btnDangXuat_Click(self):
        Session.DangXuat()
        if self.main_window:
            self.main_window.chuyen_trang("login")