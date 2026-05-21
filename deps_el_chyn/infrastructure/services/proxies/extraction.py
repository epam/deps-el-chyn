from http import HTTPStatus
from typing import Optional

from deps_extracted_data import ExtractedData, Table, TableCell
from deps_extracted_data.model.plugin import Plugin
from deps_extracted_data.serializers.base import SerializedTableCell
from deps_extracted_data.serializers.plugin import SerializedPlugin
from deps_extracted_data.serializers.v2 import (
    SaveExtractedDataRequest,
    SaveTableChunkRequest,
    SaveTableInfoRequest,
    SerializedTableFieldInfo,
)

from deps_el_chyn.domain.exceptions import (
    ExtractionPluginAttachmentError,
    SaveExtractedDataError,
)
from deps_el_chyn.extras.rest_client import BaseRESTClient

__all__ = ["ExtractionProxy", "CommandChannel"]


CommandChannel = str


class ExtractionProxy(BaseRESTClient):
    def save_extracted_data(
        self,
        extracted_data: ExtractedData,
    ) -> None:
        url = f"{self._base_url}/extracted-data/{extracted_data.document_id}"

        edata = SaveExtractedDataRequest.from_model(extracted_data)
        fields = [field.model_dump(by_alias=True) for field in edata.fields]
        groups = [group.model_dump(by_alias=True) for group in edata.groups]

        response = self._session.put(
            url,
            json={"fields": fields, "groups": groups},
            timeout=60,
            verify=False,
        )

        if not response.ok:
            raise SaveExtractedDataError(response.content)

    def save_table_info(
        self,
        document_id: int,
        field_code: str,
        table: Table,
        list_index: Optional[int] = None,
    ) -> None:
        url = f"{self._base_url}/extracted-data/{document_id}/fields/{field_code}/table/info"

        payload = SaveTableInfoRequest(
            info=SerializedTableFieldInfo.from_model(table),
            list_index=list_index,
        ).model_dump(by_alias=True)

        response = self._session.put(
            url,
            json=payload,
            timeout=60,
            verify=False,
        )

        if not response.ok:
            raise SaveExtractedDataError(response.content)

    def save_table_chunk(
        self,
        document_id: int,
        field_code: str,
        cells: list[TableCell],
        start_position: int = 0,
        list_index: Optional[int] = None,
    ) -> None:
        url = f"{self._base_url}/extracted-data/{document_id}/fields/{field_code}/table/chunk"

        payload = SaveTableChunkRequest(
            cells=[SerializedTableCell.from_model(cell) for cell in cells],
            list_index=list_index,
            start_position=start_position,
        ).model_dump(by_alias=True)

        response = self._session.put(
            url,
            json=payload,
            timeout=60,
            verify=False,
        )

        if not response.ok:
            raise SaveExtractedDataError(response.content)

    def attach_extraction_plugin(self, plugin: Plugin) -> CommandChannel:
        url = f"{self._base_url}/document-types/attach-extractor"
        serialized_plugin = SerializedPlugin.from_model(plugin).model_dump(
            by_alias=True
        )

        plugin_data = {
            "name": serialized_plugin["name"],
            "extractorType": "plugin",
            "engine": serialized_plugin["engine"],
            "language": serialized_plugin["language"],
            "imageTransformations": serialized_plugin["imageTransformations"],
            "fields": serialized_plugin["fields"],
            "description": serialized_plugin["description"],
        }

        response = self._session.post(
            url,
            json=plugin_data,
            timeout=60,
            verify=False,
        )

        if response.status_code != HTTPStatus.CREATED:
            raise ExtractionPluginAttachmentError(response.content)

        return response.json()["command_channel"]
