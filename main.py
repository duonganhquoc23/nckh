# main.py
import sys
from PyQt6.QtWidgets import QApplication, QMainWindow, QStackedWidget

# Import các giao diện
from GUI.DangNhap import DangNhap
from GUI.TrangChu import TrangChu
from GUI.Admin import Admin
from GUI.DangKy import DangKy

class MainApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Hệ thống Quản lý Lịch trình Du lịch Huế")
        self.resize(1024, 768)

        # Quản lý các màn hình
        self.stacked_widget = QStackedWidget()
        self.setCentralWidget(self.stacked_widget)

        # Khởi tạo các form (Truyền self vào để form con có thể gọi hàm chuyen_trang)
        self.dang_nhap = DangNhap(self)
        self.trang_chu = TrangChu()
        self.admin = Admin(self)
        
        # Thêm vào stack
        self.stacked_widget.addWidget(self.dang_nhap) # Index 0
        self.stacked_widget.addWidget(self.trang_chu) # Index 1
        self.stacked_widget.addWidget(self.admin)     # Index 2

        # Mặc định hiển thị Đăng Nhập
        self.stacked_widget.setCurrentWidget(self.dang_nhap)

    def chuyen_trang(self, role):
        """Hàm dùng để chuyển đổi giữa các màn hình"""
        if role == "admin":
            self.stacked_widget.setCurrentWidget(self.admin)
        elif role == "user":
            self.stacked_widget.setCurrentWidget(self.trang_chu)
        elif role == "login":
            self.stacked_widget.setCurrentWidget(self.dang_nhap)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainApp()
    window.show()
    sys.exit(app.exec())