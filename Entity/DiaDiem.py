from dataclasses import dataclass

@dataclass
class DiaDiem:
    MaDiaDiem: int = 0
    TenDiaDiem: str = ""
    LoaiDiaDiem: str = ""
    HinhAnh: str = ""
    DiaChiChiTiet: str = ""
    TrangThai: str = ""
    MoTa: str = ""
    ThoiGianMoCua: str = ""
    ViDo: float = 0.0
    KinhDo: float = 0.0
    GiaNguoiLon: float = 0.0
    GiaTreEm: float = 0.0