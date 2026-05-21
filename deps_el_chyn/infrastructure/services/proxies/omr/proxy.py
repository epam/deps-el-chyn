import json
from http import HTTPStatus
from io import BytesIO
from typing import Any

from deps_el_chyn.extras.rest_client import BaseRESTClient

from ..exceptions import OMRExtractionError
from .box import Box
from .word_box import WordBox

__all__ = ["OMRProxy"]


class OMRProxy(BaseRESTClient):
    def extract_area_from_file(
        self,
        area: dict[str, Any],
        file: BytesIO,
    ):
        url = f"{self._base_url}/v1/extract_area"

        files = {"file": file}
        data = {"area": json.dumps(area)}

        response = self._session.post(
            url,
            data=data,
            files=files,
            timeout=60,
            verify=False,
        )

        if response.status_code != HTTPStatus.OK:
            raise OMRExtractionError(response.content)

        return Box(value=response.json())

    def extract_area_from_storage(
        self,
        area: dict[str, Any],
        blob_file: str,
    ):
        url = f"{self._base_url}/v2/extract-area"

        payload = {"area": area, "blobFile": blob_file}

        response = self._session.post(
            url,
            json=payload,
            timeout=60,
            verify=False,
        )

        if response.status_code != HTTPStatus.OK:
            raise OMRExtractionError(response.content)

        return WordBox.from_dict(response.json())
