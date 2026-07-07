from dataclasses import dataclass

@dataclass
class DiaiemKeHoach:
    MaDiaDiem: int = 0
    TenDiaDiem: str = ""
    LoaiDiaDiem: str = ""
    HinhAnh: str = ""
    ViDo: float = 0.0
    KinhDo: float = 0.0