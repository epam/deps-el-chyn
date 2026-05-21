from dataclasses import dataclass
from typing import Optional

from ...shared import Bbox

__all__ = ["WordBox"]


@dataclass
class WordBox:
    bbox: Bbox
    confidence: float
    content: Optional[bool] = None

    @classmethod
    def from_dict(cls, word_box: dict) -> "WordBox":
        return cls(
            bbox=Bbox.from_dict(word_box["bbox"]),
            confidence=word_box["confidence"],
            content=word_box.get("content"),
        )
