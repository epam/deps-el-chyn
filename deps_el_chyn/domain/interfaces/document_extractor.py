from typing import Optional, Protocol

from deps_extracted_data.model.extracted_data import ExtractedData
from deps_extracted_data.model.plugin import Plugin

__all__ = ["IDocumentExtractor"]


class IDocumentExtractor(Protocol):
    @property
    def plugin(self) -> Plugin:
        pass

    def extract(
        self,
        document_id: int,
        language: Optional[str] = None,
        engine: Optional[str] = None,
        **kwargs,
    ) -> ExtractedData:
        pass
