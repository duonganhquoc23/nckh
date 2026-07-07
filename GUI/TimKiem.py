import os
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLineEdit, QPushButton, QLabel, QScrollArea, QMessageBox
from PyQt6.QtGui import QPixmap, QFont
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtCore import QUrl
from DAL.DALtimKiem import DALtimKiem # Đã sửa đường dẫn import

class TimKiem(QWidget):
    def __init__(self, keyword=""):
        super().__init__()
        self.tu_khoa_ban_dau = keyword
        self.database_dia_diem = []
        self.dal_tim_kiem = DALtimKiem() # Khởi tạo DAL
        
        self.init_ui()
        self.doc_du_lieu_tu_csdl()
        
        if self.tu_khoa_ban_dau:
            self.txt_tim_kiem.setText(self.tu_khoa_ban_dau)
            self.tim_kiem_dia_diem()

    def init_ui(self):
        self.setWindowTitle("Tìm Kiếm Địa Điểm")
        main_layout = QHBoxLayout()

        self.map_view = QWebEngineView()
        self.map_view.setUrl(QUrl("https://www.google.com/maps/search/?api=1&query=16.4637,107.5908"))
        main_layout.addWidget(self.map_view, stretch=2)

        right_layout = QVBoxLayout()
        search_layout = QHBoxLayout()
        self.txt_tim_kiem = QLineEdit()
        self.btn_tim_kiem = QPushButton("Tìm Kiếm")
        self.btn_tim_kiem.clicked.connect(self.tim_kiem_dia_diem)
        
        search_layout.addWidget(self.txt_tim_kiem)
        search_layout.addWidget(self.btn_tim_kiem)
        right_layout.addLayout(search_layout)

        self.scroll_area = QScrollArea()
        self.info_widget = QWidget()
        self.info_layout = QVBoxLayout(self.info_widget)
        self.scroll_area.setWidget(self.info_widget)
        self.scroll_area.setWidgetResizable(True)
        
        right_layout.addWidget(self.scroll_area, stretch=1)
        main_layout.addLayout(right_layout, stretch=1)
        self.setLayout(main_layout)

    def doc_du_lieu_tu_csdl(self):
        try:
            # Lấy data từ DAL
            self.database_dia_diem = self.dal_tim_kiem.GetAllDiaDiem()
        except Exception as e:
            QMessageBox.critical(self, "Lỗi", f"Lỗi kết nối hoặc đọc CSDL: {str(e)}")

    def tim_kiem_dia_diem(self):
        tu_khoa = self.txt_tim_kiem.text().strip().lower()
        if not tu_khoa: return

        # Fix tên thuộc tính theo Entity (d.TenDiaDiem thay vì d.ten_dia_diem)
        dia_diem_tim_thay = next((d for d in self.database_dia_diem if d.TenDiaDiem and tu_khoa in d.TenDiaDiem.lower()), None)

        if dia_diem_tim_thay:
            url = f"https://www.google.com/maps/search/?api=1&query={dia_diem_tim_thay.ViDo},{dia_diem_tim_thay.KinhDo}"
            self.map_view.setUrl(QUrl(url))
            self.hien_thi_thong_tin(dia_diem_tim_thay)
        else:
            QMessageBox.information(self, "Thông báo", "Không tìm thấy địa điểm!")

    def hien_thi_thong_tin(self, dia_diem):
        for i in reversed(range(self.info_layout.count())): 
            self.info_layout.itemAt(i).widget().setParent(None)

        lbl_img = QLabel()
        img_path = os.path.join(os.getcwd(), "Images", dia_diem.HinhAnh) if dia_diem.HinhAnh else ""
        if os.path.exists(img_path):
            pixmap = QPixmap(img_path)
            lbl_img.setPixmap(pixmap.scaledToWidth(300))
        self.info_layout.addWidget(lbl_img)

        lbl_ten = QLabel(dia_diem.TenDiaDiem.upper())
        lbl_ten.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        self.info_layout.addWidget(lbl_ten)

        self.info_layout.addWidget(QLabel(f"📍 Địa chỉ: {dia_diem.DiaChiChiTiet}"))
        self.info_layout.addWidget(QLabel(f"🏷️ Giá vé: {dia_diem.GiaNguoiLon} đ (NL), {dia_diem.GiaTreEm} đ (TE)"))
        self.info_layout.addWidget(QLabel(f"⏰ Giờ mở cửa: {dia_diem.ThoiGianMoCua}"))
        self.info_layout.addWidget(QLabel(f"🟢 Trạng thái: {dia_diem.TrangThai}"))
        self.info_layout.addWidget(QLabel(dia_diem.MoTa))