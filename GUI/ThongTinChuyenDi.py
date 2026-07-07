import sqlite3
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QSpinBox, QLabel, QMessageBox
# Giả định bạn có các module tương ứng
# from entity import LichTrinhItem
# from dal import DALChiTietKeHoach

class ThongTinChuyenDi(QWidget):
    def __init__(self, ds_lich_trinh, ma_kh):
        super().__init__()
        self.ds_lich_trinh = ds_lich_trinh
        self.ma_ke_hoach = ma_kh
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Thông tin chuyến đi")
        layout = QVBoxLayout()

        # Tạo các SpinBox (tương đương NumericUpDown)
        self.nud_nguoi_lon = QSpinBox()
        self.nud_tre_em = QSpinBox()
        self.nud_nguoi_lon_hue = QSpinBox()
        self.nud_tre_em_hue = QSpinBox()

        layout.addWidget(QLabel("Người lớn:"))
        layout.addWidget(self.nud_nguoi_lon)
        layout.addWidget(QLabel("Trẻ em:"))
        layout.addWidget(self.nud_tre_em)
        # Tương tự cho Huế...

        self.btn_xac_nhan = QPushButton("Xác nhận")
        self.btn_xac_nhan.clicked.connect(self.btn_xac_nhan_click)
        layout.addWidget(self.btn_xac_nhan)

        self.setLayout(layout)

    def btn_xac_nhan_click(self):
        try:
            # Kết nối SQLite và dùng Transaction
            conn = sqlite3.connect("CSDL.db")
            cursor = conn.cursor()
            
            # 1. Cập nhật số lượng người vào BangKeHoach
            sql = """UPDATE BangKeHoach 
                     SET SoLuongNguoiLon=?, SoLuongTreEm=?, SLNguoiLon_Hue=?, SLTreEm_Hue=? 
                     WHERE MaKeHoach=?"""
            
            cursor.execute(sql, (
                self.nud_nguoi_lon.value(),
                self.nud_tre_em.value(),
                self.nud_nguoi_lon_hue.value(),
                self.nud_tre_em_hue.value(),
                self.ma_ke_hoach
            ))

            # 2. Lưu chi tiết lịch trình (Cần class DALChiTietKeHoach tương ứng bên Python)
            # dalCT = DALChiTietKeHoach()
            # dalCT.ThemChiTietKeHoach(self.ma_ke_hoach, self.ds_lich_trinh, conn)

            conn.commit()
            QMessageBox.information(self, "Thành công", "Lưu kế hoạch thành công!")
            self.close()

        except Exception as e:
            conn.rollback()
            QMessageBox.critical(self, "Lỗi", f"Lỗi: {str(e)}")
        finally:
            conn.close()