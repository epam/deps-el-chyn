from dataclasses import dataclass
from typing import Optional

from deps_message_flow.commands.common import Command

__all__ = ["ExtractDocument", "PerformExtractionStepReply"]


@dataclass
class ExtractDocument(Command):
    document_id: int
    language: Optional[str] = None
    engine: Optional[str] = None


@dataclass
class PerformExtractionStepReply(Command):
    error_type: Optional[str]
    error_message: Optional[str]
