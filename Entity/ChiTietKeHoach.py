from dataclasses import dataclass
from datetime import datetime

@dataclass
class ChiTietKeHoach:
    MaChiTiet: int = 0
    MaKeHoach: int = 0
    MaDiaDiem: int = 0
    ThuTu: int = 0
    Ngay: datetime = datetime.today()
    Buoi: str = ""
    ThoiGianGhe: int = 0