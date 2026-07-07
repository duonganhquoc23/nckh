import sqlite3
from PyQt6.QtWidgets import QWidget, QTableWidget, QTableWidgetItem, QMessageBox, QDialog
from DAL.DALDiaDiem import DALDiaDiem

class adminThemND(QWidget):
    def __init__(self):
        super().__init__()
        # uic.loadUi("adminThemND.ui", self)
        self.connectionString = "CSDL.db"
        self.dtDiaDiem = [] # Dùng List thay cho DataTable
        
        self.SetupDataGridView()
        self.LoadDataFromDatabase()

        # Connect events
        if hasattr(self, 'txtTimKiem'):
            self.txtTimKiem.textChanged.connect(self.TimKiemDuLieu)
        if hasattr(self, 'cbbPhanLoai'):
            self.cbbPhanLoai.addItems(["Biển", "Lăng Tẩm", "Đền Chùa", "Di Tích", "Sinh Thái", "Ăn Uống", "Lưu Trú"])
            self.cbbPhanLoai.setCurrentIndex(-1)
            self.cbbPhanLoai.currentTextChanged.connect(self.TimKiemDuLieu)
        if hasattr(self, 'btnXoa'):
            self.btnXoa.clicked.connect(self.btnXoa_Click)

    def SetupDataGridView(self):
        if not hasattr(self, 'dgvDiaDiem'): return
        self.dgvDiaDiem.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.dgvDiaDiem.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)

    def LoadDataFromDatabase(self):
        try:
            with sqlite3.connect(self.connectionString, timeout=10) as conn:
                conn.row_factory = sqlite3.Row
                cursor = conn.cursor()
                cursor.execute("SELECT * FROM DiaDiem")
                self.dtDiaDiem = [dict(row) for row in cursor.fetchall()]
                
            self.HienThiLenBang(self.dtDiaDiem)
        except Exception as ex:
            QMessageBox.critical(self, "Lỗi", str(ex))

    def HienThiLenBang(self, data_list):
        self.dgvDiaDiem.setRowCount(len(data_list))
        for row_idx, row_data in enumerate(data_list):
            self.dgvDiaDiem.setItem(row_idx, 0, QTableWidgetItem(str(row_data.get("MaDiaDiem", ""))))
            self.dgvDiaDiem.setItem(row_idx, 1, QTableWidgetItem(str(row_data.get("TenDiaDiem", ""))))
            self.dgvDiaDiem.setItem(row_idx, 2, QTableWidgetItem(str(row_data.get("DiaChiChiTiet", ""))))
            self.dgvDiaDiem.setItem(row_idx, 3, QTableWidgetItem(str(row_data.get("LoaiDiaDiem", ""))))
            
            trangThai = "Đang mở" if str(row_data.get("TrangThai")) == "1" else "Đã đóng"
            self.dgvDiaDiem.setItem(row_idx, 4, QTableWidgetItem(trangThai))
            
    def TimKiemDuLieu(self):
        tuKhoa = self.txtTimKiem.text().strip().lower()
        phanLoai = self.cbbPhanLoai.currentText().strip()
        
        ketQuaLoc = []
        for row in self.dtDiaDiem:
            ten = str(row.get("TenDiaDiem", "")).lower()
            diaChi = str(row.get("DiaChiChiTiet", "")).lower()
            loai = str(row.get("LoaiDiaDiem", ""))
            
            if tuKhoa and (tuKhoa not in ten and tuKhoa not in diaChi):
                continue
            if phanLoai and phanLoai != loai:
                continue
            ketQuaLoc.append(row)
            
        self.HienThiLenBang(ketQuaLoc)

    def btnXoa_Click(self):
        currentRow = self.dgvDiaDiem.currentRow()
        if currentRow < 0:
            QMessageBox.warning(self, "Cảnh báo", "Vui lòng chọn một địa điểm để xoá!")
            return
            
        ma = int(self.dgvDiaDiem.item(currentRow, 0).text())
        reply = QMessageBox.question(self, 'Xác nhận', 'Bạn có chắc muốn xoá địa điểm này?',
                                     QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        
        if reply == QMessageBox.StandardButton.Yes:
            try:
                with sqlite3.connect(self.connectionString, timeout=10) as conn:
                    cursor = conn.cursor()
                    cursor.execute("DELETE FROM DiaDiem WHERE MaDiaDiem = ?", (ma,))
                    conn.commit()
                self.LoadDataFromDatabase()
            except Exception as ex:
                QMessageBox.critical(self, "Lỗi", str(ex))