from dataclasses import dataclass

from .relative_area import RelativeArea

__all__ = ["SourceBboxCoordinates"]


@dataclass
class SourceBboxCoordinates:
    source_id: str
    bboxes: list[RelativeArea]

    @classmethod
    def from_dict(cls, sbc: dict) -> "SourceBboxCoordinates":
        return cls(
            source_id=sbc["sourceId"],
            bboxes=[RelativeArea.from_dict(bbox) for bbox in sbc["bboxes"]],
        )
