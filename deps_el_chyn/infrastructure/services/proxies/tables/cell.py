from dataclasses import dataclass
from typing import Optional

from .cell_coordinates import CellCoordinates
from .source_bbox_coordinates import SourceBboxCoordinates

__all__ = ["Cell"]


@dataclass
class Cell:
    value: Optional[str]
    confidence: Optional[float]
    coordinates: Optional[CellCoordinates]
    source_bbox_coordinates: list[SourceBboxCoordinates]

    @classmethod
    def from_dict(cls, cell: dict) -> "Cell":
        return cls(
            confidence=cell.get("confidence"),
            coordinates=CellCoordinates.from_dict(cell["coordinates"])
            if cell.get("coordinates")
            else None,
            value=cell.get("value"),
            source_bbox_coordinates=[
                SourceBboxCoordinates.from_dict(sbc)
                for sbc in cell["sourceBboxCoordinates"]
            ],
        )
