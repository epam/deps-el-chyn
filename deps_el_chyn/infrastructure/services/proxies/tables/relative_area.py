from dataclasses import dataclass

__all__ = ["RelativeArea"]


@dataclass
class RelativeArea:
    top: float
    left: float
    width: float
    height: float

    @classmethod
    def from_dict(cls, coordinates: dict) -> "RelativeArea":
        return cls(
            top=coordinates["y"],
            left=coordinates["x"],
            width=coordinates["w"],
            height=coordinates["h"],
        )
