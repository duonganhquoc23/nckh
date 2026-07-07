from dataclasses import dataclass
from typing import Optional

@dataclass
class DanhGiaDiaDiemTemp:
    MaDiaDiem: int = 0
    SoSao: int = 0
    NoiDung: str = ""
    HinhAnh: Optional[bytes] = None