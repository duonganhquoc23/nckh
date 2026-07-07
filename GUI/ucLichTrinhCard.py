from PyQt6.QtWidgets import QWidget, QLabel, QHBoxLayout, QFrame
from PyQt6.QtCore import Qt, QMimeData
from PyQt6.QtGui import QDrag

class UcLichTrinhCard(QFrame):
    def __init__(self, item_data):
        super().__init__()
        self.item_data = item_data
        self.init_ui()

    def init_ui(self):
        self.setAcceptDrops(True)
        self.setStyleSheet("background-color: white; border-radius: 5px;")
        layout = QHBoxLayout()
        
        # Đã fix lại thành ThuTu và TenDiaDiem thay vì thu_tu, ten_dia_diem
        self.lbl_so_thu_tu = QLabel(str(self.item_data.ThuTu))
        self.lbl_ten_dia_diem = QLabel(self.item_data.TenDiaDiem)
        
        layout.addWidget(self.lbl_so_thu_tu)
        layout.addWidget(self.lbl_ten_dia_diem)
        self.setLayout(layout)

    def set_so_thu_tu(self, so):
        self.lbl_so_thu_tu.setText(str(so))

    def cap_nhat_che_do_edit(self, is_edit):
        if is_edit:
            self.setStyleSheet("background-color: whitesmoke; border: 1px solid black;")
        else:
            self.setStyleSheet("background-color: white; border: none;")

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            drag = QDrag(self)
            mime_data = QMimeData()
            mime_data.setText(self.lbl_ten_dia_diem.text())
            drag.setMimeData(mime_data)
            drag.exec(Qt.DropAction.MoveAction)