from dataclasses import dataclass
from typing import Optional

from .cell import Cell
from .column import Column
from .relative_area import RelativeArea
from .row import Row
from .source_bbox_coordinates import SourceBboxCoordinates

__all__ = ["Table"]


@dataclass
class Table:
    cells: list[Cell]
    rows: list[Row]
    columns: list[Column]
    coordinates: Optional[RelativeArea]
    source_bbox_coordinates: Optional[SourceBboxCoordinates]

    @classmethod
    def from_dict(cls, table: dict) -> "Table":
        return cls(
            cells=[Cell.from_dict(cell) for cell in table["cells"]],
            rows=[Row.from_dict(row) for row in table["rows"]],
            columns=[Column.from_dict(column) for column in table["columns"]],
            coordinates=RelativeArea.from_dict(table["coordinates"])
            if table.get("coordinates")
            else None,
            source_bbox_coordinates=SourceBboxCoordinates.from_dict(
                table["sourceBboxCoordinates"]
            )
            if table.get("sourceBboxCoordinates")
            else None,
        )
