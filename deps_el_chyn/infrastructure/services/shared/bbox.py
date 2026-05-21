from dataclasses import dataclass

__all__ = ["Bbox"]


@dataclass
class Bbox:
    y: float
    x: float
    w: float
    h: float

    @classmethod
    def from_dict(cls, coordinates: dict) -> "Bbox":
        return cls(
            y=coordinates["y"],
            x=coordinates["x"],
            w=coordinates["w"],
            h=coordinates["h"],
        )
