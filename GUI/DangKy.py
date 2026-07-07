import re
from PyQt6.QtWidgets import QWidget, QMessageBox, QLineEdit
from BUS.DangKyBUS import DangKyBUS
from DAL.DALDangKy import DALDangKy

class DangKy(QWidget):
    def __init__(self):
        super().__init__()
        # uic.loadUi("DangKy.ui", self)
        self.InitEvents()

    def InitEvents(self):
        if hasattr(self, 'btnDangKy'):
            self.btnDangKy.clicked.connect(self.btnDangKy_Click)
        if hasattr(self, 'chkHienMatKhau'):
            self.chkHienMatKhau.stateChanged.connect(self.chkHienMatKhau_CheckedChanged)

    def chkHienMatKhau_CheckedChanged(self, state):
        if state == 2: # Qt.CheckState.Checked
            self.txtMatKhau.setEchoMode(QLineEdit.EchoMode.Normal)
        else:
            self.txtMatKhau.setEchoMode(QLineEdit.EchoMode.Password)

    def btnDangKy_Click(self):
        ten = self.txtTenDangKy.text().strip()
        email = self.txtEmail.text().strip()
        sdt = self.txtSoDienThoai.text().strip()
        mk = self.txtMatKhau.text()

        if not ten:
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập tên đăng ký!")
            return
        if not email:
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập email!")
            return
        if not sdt or len(sdt) < 10:
            QMessageBox.warning(self, "Lỗi", "Số điện thoại không hợp lệ!")
            return

        dalDangKy = DALDangKy()
        if dalDangKy.KiemTraSDTDaTonTai(sdt):
            QMessageBox.warning(self, "Lỗi", "Số điện thoại này đã được đăng ký!")
            return

        if not mk or len(mk) < 6:
            QMessageBox.warning(self, "Lỗi", "Mật khẩu phải có ít nhất 6 ký tự!")
            return

        mauEmail = r"^[^@\s]+@gmail\.com$"
        if not re.match(mauEmail, email, re.IGNORECASE):
            QMessageBox.warning(self, "Lỗi", "Email phải là tài khoản @gmail.com hợp lệ!")
            return

        if dalDangKy.KiemTraEmailDaTonTai(email):
            QMessageBox.warning(self, "Lỗi", "Email này đã được đăng ký!")
            return

        bus = DangKyBUS()
        kq = bus.ThemNguoiDung(ten, sdt, email, mk)

        if kq:
            QMessageBox.information(self, "Thông báo", "Đăng ký thành công!")
            self.txtTenDangKy.clear()
            self.txtEmail.clear()
            self.txtSoDienThoai.clear()
            self.txtMatKhau.clear()
            
            self.hide()
            # Mở form Đăng nhập...
        else:
            QMessageBox.warning(self, "Lỗi", "Đăng ký thất bại!")