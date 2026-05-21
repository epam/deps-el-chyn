from dataclasses import dataclass
from typing import Optional

from ...shared import Bbox

__all__ = ["ValueData"]


@dataclass
class ValueData:
    value: str
    coordinates: Bbox
    confidence: Optional[float]
    source_id: str

    @classmethod
    def from_dict(cls, value_data: dict) -> "ValueData":
        return cls(
            value=value_data["value"],
            coordinates=Bbox.from_dict(value_data["coordinates"]),
            confidence=value_data.get("confidence"),
            source_id=value_data["sourceId"],
        )
