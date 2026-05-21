from dataclasses import dataclass

__all__ = ["Row"]


@dataclass
class Row:
    y: float

    @classmethod
    def from_dict(cls, row: dict) -> "Row":
        return cls(y=row["y"])
