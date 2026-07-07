import sqlite3
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QLabel, 
                             QLineEdit, QPushButton, QMessageBox)
from PyQt6.QtCore import Qt
from DAL.DALDangNhap import DALDangNhap
from Session import Session

class DangNhap(QWidget):
    def __init__(self, main_window=None):
        super().__init__()
        self.main_window = main_window
        
        # Gọi hàm tự vẽ giao diện thay vì load file .ui
        self.init_ui()
        self.InitEvents()

    def init_ui(self):
        self.setWindowTitle("Đăng Nhập")
        self.resize(400, 300)
        
        # Tạo Layout chính
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        
        # Tiêu đề
        lbl_title = QLabel("ĐĂNG NHẬP HỆ THỐNG")
        lbl_title.setStyleSheet("font-size: 20px; font-weight: bold; margin-bottom: 20px; color: #2C3E50;")
        lbl_title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(lbl_title)
        
        # Ô nhập Tên đăng nhập
        self.txtTenDangNhap = QLineEdit()
        self.txtTenDangNhap.setPlaceholderText("Nhập tên đăng nhập...")
        self.txtTenDangNhap.setMinimumHeight(35)
        layout.addWidget(QLabel("Tên đăng nhập:"))
        layout.addWidget(self.txtTenDangNhap)
        
        # Ô nhập Mật khẩu
        self.txtMatKhau = QLineEdit()
        self.txtMatKhau.setPlaceholderText("Nhập mật khẩu...")
        self.txtMatKhau.setEchoMode(QLineEdit.EchoMode.Password) # Ẩn ký tự mật khẩu
        self.txtMatKhau.setMinimumHeight(35)
        layout.addWidget(QLabel("Mật khẩu:"))
        layout.addWidget(self.txtMatKhau)
        
        # Nút Đăng nhập
        self.btnDangNhap = QPushButton("Đăng Nhập")
        self.btnDangNhap.setMinimumHeight(40)
        self.btnDangNhap.setStyleSheet("background-color: #4CAF50; color: white; font-weight: bold; font-size: 14px; margin-top: 15px;")
        layout.addWidget(self.btnDangNhap)
        
        # Gán layout cho Widget
        self.setLayout(layout)

    def InitEvents(self):
        # Bắt sự kiện khi click nút Đăng Nhập
        self.btnDangNhap.clicked.connect(self.btnDangNhap_Click)

    def btnDangNhap_Click(self):
        taiKhoan = self.txtTenDangNhap.text().strip()
        matKhau = self.txtMatKhau.text().strip()

        if not taiKhoan:
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập tên đăng nhập!")
            self.txtTenDangNhap.setFocus()
            return
        if not matKhau:
            QMessageBox.warning(self, "Lỗi", "Vui lòng nhập mật khẩu!")
            self.txtMatKhau.setFocus()
            return

        # Kiểm tra Quyền ADMIN
        if taiKhoan == "admin" and matKhau == "admin123":
            Session.DaDangNhap = True
            Session.TenDangNhap = "admin"
            if self.main_window:
                self.main_window.chuyen_trang("admin") # Chuyển sang màn hình admin
            return

        # Kiểm tra Quyền USER
        with sqlite3.connect("CSDL.db", timeout=10) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            cursor.execute("SELECT MaNguoiDung, TenDangNhap FROM NguoiDung WHERE TenDangNhap = ? AND MatKhau = ?", (taiKhoan, matKhau))
            reader = cursor.fetchone()

            if reader:
                Session.MaNguoiDung = int(reader["MaNguoiDung"])
                Session.TenDangNhap = reader["TenDangNhap"]
                Session.DaDangNhap = True
                if self.main_window:
                    self.main_window.chuyen_trang("user") # Chuyển sang màn hình trang chủ
            else:
                QMessageBox.warning(self, "Thông báo", "Tên đăng nhập hoặc mật khẩu không đúng!")