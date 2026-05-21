import json
from http import HTTPStatus
from io import BytesIO
from typing import Any, Optional

from deps_el_chyn.extras.domain.entities import TextLineModel, WordBoxModel
from deps_el_chyn.extras.domain.exceptions import OCREngineNotFoundError, OCRError
from deps_el_chyn.extras.rest_client import BaseRESTClient

__all__ = ["OCRProxy"]


class OCRProxy(BaseRESTClient):
    def extract_text(
        self,
        image: BytesIO,
        ocr_engine: str = "TESSERACT",
        language: Optional[str] = "eng",
        engine_settings: Optional[dict[str, Any]] = None,
    ) -> list[TextLineModel]:
        url = f"{self._base_url}/extract-text"

        image.seek(0)

        files = {"file": image}
        settings = json.dumps(engine_settings) if engine_settings else "{}"
        data = {
            "engine": ocr_engine,
            "language": language,
            "engineSettings": settings,
        }

        response = self._session.post(
            url,
            data=data,
            files=files,
            timeout=120,
            verify=False,
        )

        if response.status_code != HTTPStatus.OK:
            self._raise_exception(response)

        return [TextLineModel(**text_line) for text_line in response.json()]

    def extract_area(
        self,
        filename: str,
        ocr_engine: str = "TESSERACT",
        language: str = "eng",
        area: Optional[dict[str, float]] = None,
        engine_settings: Optional[dict[str, Any]] = None,
        force_ocr: Optional[bool] = False,
    ) -> WordBoxModel:
        url = f"{self._base_url}/extract-area"

        response = self._session.post(
            url,
            json={
                "blobFile": filename,
                "engine": ocr_engine,
                "language": language,
                "area": area,
                "engineSettings": engine_settings,
                "forceOCR": force_ocr,
            },
            timeout=120,
            verify=False,
        )
        if response.status_code != HTTPStatus.OK:
            self._raise_exception(response)

        return WordBoxModel(**response.json())

    @staticmethod
    def _raise_exception(response) -> None:
        if response.status_code in (404, 422):
            raise OCREngineNotFoundError(response.json())
        else:
            raise OCRError(response.json())
