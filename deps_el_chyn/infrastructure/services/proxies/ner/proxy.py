import json
from http import HTTPStatus
from typing import Any

from deps_el_chyn.extras.rest_client import BaseRESTClient

from ..exceptions import NERExtractionError
from .ner_data import NerData

__all__ = ["NERProxy"]


class NERProxy(BaseRESTClient):
    def get_parsed_data_from_textlines(
        self,
        ocr_data: list[dict[str, Any]],
        source_id: str,
    ):
        url = f"{self._base_url}/document/evaluate"

        payload = {
            "ocrData": ocr_data,
            "sourceId": source_id,
        }

        response = self._session.post(
            url,
            json=payload,
            timeout=60,
            verify=False,
        )

        if response.status_code != HTTPStatus.OK:
            raise NERExtractionError(response.content)

        return [NerData.from_dict(ner_data) for ner_data in response.json()]
