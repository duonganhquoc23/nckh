from dataclasses import dataclass

@dataclass
class LichTrinhItem:
    ThuTu: int = 0
    Ngay: int = 0
    Gio: str = ""
    Buoi: str = ""
    MaDiaDiem: int = 0
    TenDiaDiem: str = ""
    DiaChiChiTiet: str = ""
    LoaiDiaDiem: str = ""
    ViDo: float = 0.0
    KinhDo: float = 0.0
    KhoangCachKm: float = 0.0