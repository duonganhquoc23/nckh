from dataclasses import dataclass
from datetime import datetime

@dataclass
class SuKien:
    MaSuKien: int = 0
    TenSuKien: str = ""
    DiaDiem: str = ""
    NgayDienRa: datetime = datetime.today()
    HinhAnh: str = ""