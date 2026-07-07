import sqlite3
import os
from datetime import datetime
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton, QLineEdit, QFrame
from PyQt6.QtGui import QPixmap, QColor
from PyQt6.QtCore import Qt

class TrangChu(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()
        self.tai_du_lieu_tu_bang_trang_chu()

    def init_ui(self):
        self.setWindowTitle("Trang Chủ")
        main_layout = QVBoxLayout()
        self.setStyleSheet("background-color: ghostwhite;")

        # Search Bar
        self.txt_tim_kiem = QLineEdit()
        self.txt_tim_kiem.setPlaceholderText("Bạn muốn đi đâu hôm nay?")
        main_layout.addWidget(self.txt_tim_kiem)

        # Panel Sự Kiện
        self.pnl_su_kien = QFrame()
        self.pnl_su_kien.setStyleSheet("background-color: white; border-radius: 15px; border: 1px solid #ccc;")
        su_kien_layout = QVBoxLayout(self.pnl_su_kien)

        self.lbl_trang_thai_su_kien = QLabel("SỰ KIỆN SẮP DIỄN RA")
        self.lbl_trang_thai_su_kien.setStyleSheet("color: #FF6A3D; font-weight: bold; font-size: 16px;")
        
        self.lbl_ngay_dien_ra = QLabel("📅 Đang cập nhật...")
        self.lbl_ten_su_kien = QLabel("ĐANG CHỜ DỮ LIỆU...")
        self.lbl_dia_diem_su_kien = QLabel("📍 Chưa có địa điểm")
        
        self.pic_anh_tron = QLabel()
        
        su_kien_layout.addWidget(self.lbl_trang_thai_su_kien)
        su_kien_layout.addWidget(self.lbl_ngay_dien_ra)
        su_kien_layout.addWidget(self.lbl_ten_su_kien)
        su_kien_layout.addWidget(self.lbl_dia_diem_su_kien)
        su_kien_layout.addWidget(self.pic_anh_tron)

        main_layout.addWidget(self.pnl_su_kien)
        self.setLayout(main_layout)

    def tai_du_lieu_tu_bang_trang_chu(self):
        try:
            conn = sqlite3.connect("CSDL.db")
            cursor = conn.cursor()
            # FIX: Sửa NgayDienRa thành NgayDang
            cursor.execute("SELECT TieuDe, DiaDiem, NgayDang, HinhAnh FROM TrangChu ORDER BY NgayDang DESC LIMIT 1")
            row = cursor.fetchone()

            if row:
                tieu_de, dia_diem, ngay_dien_ra_str, hinh_anh = row
                
                self.lbl_ten_su_kien.setText(tieu_de)
                self.lbl_dia_diem_su_kien.setText(f"📍 {dia_diem}")
                
                # Xử lý ngày tháng
                try:
                    # Cắt chuỗi nếu ngày giờ có chứa thời gian (VD: 2026-03-15 10:00:00)
                    ngay_su_kien = datetime.strptime(ngay_dien_ra_str.split(" ")[0], "%Y-%m-%d").date()
                    hom_nay = datetime.today().date()

                    if ngay_su_kien == hom_nay:
                        self.lbl_trang_thai_su_kien.setText("🔴 SỰ KIỆN ĐANG DIỄN RA")
                        self.lbl_trang_thai_su_kien.setStyleSheet("color: red; font-weight: bold;")
                    elif ngay_su_kien > hom_nay:
                        self.lbl_trang_thai_su_kien.setText("🟠 SỰ KIỆN SẮP DIỄN RA")
                    else:
                        self.lbl_trang_thai_su_kien.setText("⚫ SỰ KIỆN ĐÃ KẾT THÚC")
                        self.lbl_trang_thai_su_kien.setStyleSheet("color: gray; font-weight: bold;")
                    
                    self.lbl_ngay_dien_ra.setText(f"📅 {ngay_su_kien.strftime('%d/%m/%Y')}")
                except Exception as e:
                    self.lbl_ngay_dien_ra.setText(f"📅 {ngay_dien_ra_str}")

                # Load hình ảnh
                img_path = os.path.join(os.getcwd(), "Images", hinh_anh if hinh_anh else "")
                if os.path.exists(img_path):
                    pixmap = QPixmap(img_path)
                    self.pic_anh_tron.setPixmap(pixmap.scaled(420, 260, Qt.AspectRatioMode.KeepAspectRatio))

            conn.close()
        except Exception as e:
            print("Lỗi SQLite:", e)