import logging
from typing import Optional

from deps_extracted_data.model.plugin import Plugin

from deps_el_chyn.infrastructure.services import (
    CommandChannel,
    ExtractionProxy,
    ExtractionService,
)

logger = logging.getLogger(__name__)


__all__ = ["Application"]


class Application:
    def __init__(
        self,
        extraction_proxy: ExtractionProxy,
        extraction_service: ExtractionService,
    ):
        self._extraction_proxy = extraction_proxy
        self._extraction_service = extraction_service

    def get_command_channel(self, plugin: Plugin) -> CommandChannel:
        logger.info(f"Registering plugin {plugin.name}...")
        command_channel = self.attach_plugin(plugin)

        return command_channel

    def attach_plugin(self, plugin: Plugin) -> CommandChannel:
        return self._extraction_proxy.attach_extraction_plugin(plugin=plugin)

    def extract_document(
        self,
        document_id: int,
        language: Optional[str] = None,
        engine: Optional[str] = None,
    ) -> None:
        self._extraction_service.extract_document(document_id, language, engine)
