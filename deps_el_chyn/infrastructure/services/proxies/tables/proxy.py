import json
from http import HTTPStatus
from io import BytesIO
from typing import Any, Optional

from deps_el_chyn.extras.rest_client import BaseRESTClient

from ..exceptions import TableDetectionError
from .table import Table

__all__ = ["TablesProxy"]


class TablesProxy(BaseRESTClient):
    def detect_tables_from_file(
        self,
        file: BytesIO,
        ocr_engine: Optional[str] = "TESSERACT",
        table_detection_engine: Optional[str] = "DEPS_DETECTOR",
        language: Optional[str] = "eng",
        source_id: Optional[str] = None,
    ):
        url = f"{self._base_url}/file/detect"
        files = {"file": file}
        data = {
            "ocrEngine": ocr_engine,
            "tableDetectionEngine": table_detection_engine,
            "language": language,
            "sourceId": source_id,
        }

        response = self._session.post(
            url,
            data=data,
            files=files,
            timeout=600,
            verify=False,
        )

        if response.status_code != HTTPStatus.OK:
            raise TableDetectionError(response.content)

        return [Table.from_dict(table) for table in response.json()]

    def detect_tables_from_storage(
        self,
        blob_file: str,
        ocr_engine: Optional[str] = "TESSERACT",
        table_detection_engine: Optional[str] = "DEPS_DETECTOR",
        language: Optional[str] = "eng",
        area: Optional[dict[str, Any]] = None,
        transformations: Optional[dict[str, Any]] = None,
        source_id: Optional[str] = None,
    ):
        url = f"{self._base_url}/storage/detect"

        payload = {
            "ocrEngine": ocr_engine,
            "tableDetectionEngine": table_detection_engine,
            "language": language,
            "area": area,
            "blobFile": blob_file,
            "sourceId": source_id,
            "transformations": transformations,
        }

        response = self._session.post(
            url,
            json=payload,
            timeout=600,
            verify=False,
        )

        if response.status_code != HTTPStatus.OK:
            raise TableDetectionError(response.content)

        return [Table.from_dict(table) for table in response.json()]
