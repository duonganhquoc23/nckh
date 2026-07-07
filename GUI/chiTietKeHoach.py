import math
import os
from PyQt6.QtWidgets import QWidget, QMessageBox, QGridLayout
from PyQt6.QtCore import QUrl
from PyQt6.QtWebEngineWidgets import QWebEngineView
from DAL.DALGoiYLichTrinh import DALGoiYLichTrinh
from DAL.DALBangKeHoach import DALBangKeHoach
from DAL.DALChiTietKeHoach import DALChiTietKeHoach
from Entity.BangKeHoach import BangKeHoach

class chiTietKeHoach(QWidget):
    def __init__(self, dsDiaDiem=None, ngayBatDau=None, ngayKetThuc=None):
        super().__init__()
        # uic.loadUi("chiTietKeHoach.ui", self)
        self.dsDiaDiem = dsDiaDiem or []
        self.ngayBatDau = ngayBatDau
        self.ngayKetThuc = ngayKetThuc
        self.dsLichTrinh = []
        self.ngayDangChon = 1
        
        self.dalLT = DALGoiYLichTrinh()
        self.dalKeHoach = DALBangKeHoach()
        self.dalChiTiet = DALChiTietKeHoach()
        
        # WebView 
        self.webView21 = QWebEngineView()
        # Giả sử bạn add webView21 vào layout có sẵn trên form...

    def VeBanDo(self, dsTheoNgay):
        if not dsTheoNgay:
            return
            
        path = os.path.join(os.getcwd(), "map.html")
        self.webView21.load(QUrl.fromLocalFile(path))
        
        # Đợi load xong thì chạy JS
        self.webView21.loadFinished.connect(lambda ok: self.ChayJSMap(dsTheoNgay) if ok else None)

    def ChayJSMap(self, lichTrinhTheoNgay):
        js = "xoaTatCa();\n"
        for i, item in enumerate(lichTrinhTheoNgay):
            tenAnToan = item.TenDiaDiem.replace("'", "\\'")
            js += f"themMarker({item.ViDo}, {item.KinhDo}, '{tenAnToan}', {i+1});\n"
            
        if len(lichTrinhTheoNgay) > 1:
            js += "var latlngs = [\n"
            for item in lichTrinhTheoNgay:
                js += f"[{item.ViDo}, {item.KinhDo}],\n"
            js += "];\n themDuong(latlngs);"
            
        self.webView21.page().runJavaScript(js)

    def CapNhatTongQuangDuong(self):
        tongKm = 0.0
        for i in range(len(self.dsLichTrinh) - 1):
            if self.dsLichTrinh[i].Ngay == self.dsLichTrinh[i+1].Ngay:
                tongKm += self.dalLT.TinhKhoangCachPublic(self.dsLichTrinh[i], self.dsLichTrinh[i+1])
        
        if hasattr(self, 'lblTongQuangDuong'):
            self.lblTongQuangDuong.setText(f"{tongKm:.1f} km")