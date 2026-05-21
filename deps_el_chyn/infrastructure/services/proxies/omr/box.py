from dataclasses import dataclass
from typing import Optional

__all__ = ["Box"]


@dataclass
class Box:
    value: Optional[bool] = None
