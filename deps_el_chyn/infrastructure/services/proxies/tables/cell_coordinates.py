from dataclasses import dataclass

__all__ = ["CellCoordinates"]


@dataclass
class CellCoordinates:
    column: int
    row: int
    column_span: int
    row_span: int
    page: int

    @classmethod
    def from_dict(cls, coord: dict) -> "CellCoordinates":
        return cls(
            column=coord["column"],
            row=coord["row"],
            column_span=coord["colspan"],
            row_span=coord["rowspan"],
            page=coord["page"],
        )
