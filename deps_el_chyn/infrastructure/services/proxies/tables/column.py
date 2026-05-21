from dataclasses import dataclass

__all__ = ["Column"]


@dataclass
class Column:
    x: float

    @classmethod
    def from_dict(cls, column: dict) -> "Column":
        return cls(x=column["x"])
