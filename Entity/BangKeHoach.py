from dataclasses import dataclass
from datetime import datetime

@dataclass
class BangKeHoach:
    MaKeHoach: int = 0
    MaNguoiDung: int = 0
    NgayBatDau: datetime = datetime.today()
    NgayKetThuc: datetime = datetime.today()
    SoLuongNguoiLon: int = 0
    SoLuongTreEm: int = 0
    SLNguoiLon_Hue: int = 0
    SLTreEm_Hue: int = 0
    TrangThai: int = 0
    NganSachDuKien: float = 0.0
    NganSach: float = 0.0
    ViDoNguoiDung: float = 0.0
    KinhDoNguoiDung: float = 0.0