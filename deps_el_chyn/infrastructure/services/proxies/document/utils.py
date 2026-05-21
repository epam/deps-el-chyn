from cgi import parse_header
from typing import Optional
from urllib.parse import unquote

from requests.models import Response

from ...shared import File
from ..constants import ContentDispositions, ResponseHeaders

__all__ = ["DocumentFilesResponse"]


class DocumentFilesResponse:
    def __init__(self, response: Response) -> None:
        self._response = response
        self._parse_response()

    @property
    def file(self) -> File:
        if hasattr(self, "_file"):
            return self._file
        raise RuntimeError("'file' is not defined")

    def _parse_response(self) -> None:
        disposition, file_name = self._parse_content_disposition_header()

        if disposition == ContentDispositions.INLINE:
            self._file = File(file_name, self._response.content)
        else:
            raise NotImplementedError(
                f"Handling of '{disposition}' content-disposition is not implemented"
            )

    def _parse_content_disposition_header(self) -> tuple[str, str]:
        disposition, params = parse_header(
            self._response.headers[ResponseHeaders.CONTENT_DISPOSITION]
        )
        file_name = unquote(params["filename"])
        return disposition, file_name
