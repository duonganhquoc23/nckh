import os
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QComboBox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from BUS.TongQuanBUS import TongQuanBUS # Đã sửa import

class TongQuan(QWidget):
    def __init__(self):
        super().__init__()
        self.bus = TongQuanBUS()
        self.init_ui()
        self.load_data()

    def init_ui(self):
        main_layout = QVBoxLayout()
        self.cbo_thong_ke = QComboBox()
        self.cbo_thong_ke.addItems(["Ngày", "Tháng", "Quý", "Năm"])
        self.cbo_thong_ke.currentTextChanged.connect(self.thay_doi_thong_ke)
        main_layout.addWidget(self.cbo_thong_ke)

        self.chart_layout = QHBoxLayout()
        main_layout.addLayout(self.chart_layout)
        self.setLayout(main_layout)

    def load_data(self):
        # Mở comment và gọi hàm đúng tên trong BUS
        dt_nguoi_dung = self.bus.ThongKeNguoiDungTheoNgay()
        dt_dia_diem = self.bus.ThongKeDiaDiemTheoLoai()

    def thay_doi_thong_ke(self, text):
        pass

    def ve_bieu_do_duong(self, labels, values):
        self.clear_layout(self.chart_layout)
        fig, ax = plt.subplots()
        ax.plot(labels, values, marker='o', color='#7B3FE4', linewidth=3)
        ax.fill_between(labels, values, color='#7B3FE4', alpha=0.2)
        
        canvas = FigureCanvas(fig)
        self.chart_layout.addWidget(canvas)

    def ve_bieu_do_tron(self, labels, values):
        fig, ax = plt.subplots()
        colors = ['#8B5CF6', '#3B82F6', '#2DD4BF', '#FACC15', '#FB923C', '#F472B6', '#4ADE80']
        ax.pie(values, labels=labels, colors=colors, autopct='%1.1f%%', startangle=90)
        ax.axis('equal') 
        
        canvas = FigureCanvas(fig)
        self.chart_layout.addWidget(canvas)

    def clear_layout(self, layout):
        if layout is not None:
            while layout.count():
                item = layout.takeAt(0)
                widget = item.widget()
                if widget is not None:
                    widget.deleteLater()