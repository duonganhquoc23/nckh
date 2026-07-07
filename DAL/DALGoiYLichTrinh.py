import sqlite3
import math
from Entity.DiaDiem import DiaDiem
from Entity.LichTrinhItem import LichTrinhItem

class DALGoiYLichTrinh:
    TIME_THAM_QUAN = 2.0
    TIME_AN_UONG = 1.0

    def __init__(self):
        self.connStr = "CSDL.db"
        self.soDiaDiemTrongNgay = 0

    def LayDanhSachDiaDiem(self, dsMa: list) -> list:
        ds = []
        with sqlite3.connect(self.connStr, timeout=10) as conn:
            conn.row_factory = sqlite3.Row
            cursor = conn.cursor()
            for ma in dsMa:
                cursor.execute("SELECT * FROM DiaDiem WHERE MaDiaDiem=?", (ma,))
                rd = cursor.fetchone()
                if rd:
                    d = DiaDiem()
                    d.MaDiaDiem = int(rd["MaDiaDiem"])
                    d.TenDiaDiem = rd["TenDiaDiem"]
                    d.LoaiDiaDiem = rd["LoaiDiaDiem"]
                    d.DiaChiChiTiet = rd["DiaChiChiTiet"]
                    d.ViDo = float(rd["ViDo"])
                    d.KinhDo = float(rd["KinhDo"])
                    ds.append(d)
        return ds

    def TinhKhoangCachPublic(self, a: LichTrinhItem, b: LichTrinhItem) -> float:
        d1 = DiaDiem(); d1.ViDo = a.ViDo; d1.KinhDo = a.KinhDo
        d2 = DiaDiem(); d2.ViDo = b.ViDo; d2.KinhDo = b.KinhDo
        return self._KhoangCach(d1, d2)

    def GoiY(self, ds: list, soNgay: int) -> list:
        anUong = [x for x in ds if x.LoaiDiaDiem == "Ăn Uống"]
        luuTru = next((x for x in ds if x.LoaiDiaDiem == "Lưu Trú"), None)
        thamQuan = [x for x in ds if x.LoaiDiaDiem not in ("Ăn Uống", "Lưu Trú")]

        if not anUong: return []

        ketQua = []
        daThemThamQuan = set()
        currentPos = luuTru if luuTru else (thamQuan[0] if thamQuan else None)

        for ngay in range(1, soNgay + 1):
            limit = (len(thamQuan) // soNgay) + (1 if ngay <= (len(thamQuan) % soNgay) else 0)
            dsThamQuanNgay = self._LayDiaDiemTheoNgay(currentPos, thamQuan, daThemThamQuan, limit)
            # Cập nhật lại vị trí hiện tại
            if dsThamQuanNgay:
                currentPos = dsThamQuanNgay[-1]
            self._PhanBoNgay(ngay, dsThamQuanNgay, anUong, luuTru, ketQua)
            
        return ketQua

    def _PhanBoNgay(self, ngay: int, tqDay: list, allAnUong: list, hotel: DiaDiem, ketQua: list):
        baseIdx = (ngay - 1) * 3
        auSang = allAnUong[baseIdx % len(allAnUong)]
        auTrua = allAnUong[(baseIdx + 1) % len(allAnUong)]
        auToi = allAnUong[(baseIdx + 2) % len(allAnUong)]

        ketQua.append(self._TaoItem(len(ketQua) + 1, ngay, "Sáng", auSang))
        for d in tqDay[:2]:
            ketQua.append(self._TaoItem(len(ketQua) + 1, ngay, "Sáng", d))

        ketQua.append(self._TaoItem(len(ketQua) + 1, ngay, "Trưa", auTrua))
        if hotel:
            ketQua.append(self._TaoItem(len(ketQua) + 1, ngay, "Trưa", hotel))

        for d in tqDay[2:]:
            ketQua.append(self._TaoItem(len(ketQua) + 1, ngay, "Chiều", d))

        ketQua.append(self._TaoItem(len(ketQua) + 1, ngay, "Tối", auToi))
        ketQua.append(self._TaoItem(len(ketQua) + 1, ngay, "Tối", allAnUong[(baseIdx + 3) % len(allAnUong)]))

    def _LayDiaDiemTheoNgay(self, current: DiaDiem, pool: list, daThem: set, limit: int) -> list:
        lst = []
        if not pool: return lst
        while len(lst) < limit:
            remaining = [x for x in pool if x.MaDiaDiem not in daThem]
            if not remaining: break
            tempCurrent = current
            # Tìm điểm gần nhất
            next_d = min(remaining, key=lambda x: self._KhoangCach(tempCurrent, x))
            lst.append(next_d)
            daThem.add(next_d.MaDiaDiem)
            current = next_d
        return lst

    def _KhoangCach(self, a: DiaDiem, b: DiaDiem) -> float:
        if not a or not b: return 0.0
        R = 6371
        dLat = (b.ViDo - a.ViDo) * math.pi / 180
        dLon = (b.KinhDo - a.KinhDo) * math.pi / 180
        lat1 = a.ViDo * math.pi / 180
        lat2 = b.ViDo * math.pi / 180
        x = math.sin(dLat / 2) * math.sin(dLat / 2) + math.cos(lat1) * math.cos(lat2) * math.sin(dLon / 2) * math.sin(dLon / 2)
        return R * 2 * math.atan2(math.sqrt(x), math.sqrt(1 - x))

    def _TaoItem(self, stt: int, ngay: int, buoi: str, d: DiaDiem) -> LichTrinhItem:
        item = LichTrinhItem()
        item.ThuTu = stt
        item.Ngay = ngay
        item.Buoi = buoi
        item.MaDiaDiem = d.MaDiaDiem
        item.TenDiaDiem = d.TenDiaDiem
        item.DiaChiChiTiet = d.DiaChiChiTiet
        item.ViDo = d.ViDo
        item.KinhDo = d.KinhDo
        return item