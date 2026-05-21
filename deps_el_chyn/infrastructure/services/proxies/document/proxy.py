from http import HTTPStatus

from deps_el_chyn.extras.rest_client import BaseRESTClient

from ...shared import File
from ..exceptions import FindDocumentFileError
from .utils import DocumentFilesResponse

__all__ = ["DocumentProxy"]


class DocumentProxy(BaseRESTClient):
    def find_document_original_file(self, document_id: str) -> File:
        url = f"{self._base_url}/api/document/v1/documents/{document_id}/files"

        response = self._session.get(
            url=url,
            timeout=60,
            verify=False,
        )

        if response.status_code != HTTPStatus.OK:
            raise FindDocumentFileError(response.content)

        return DocumentFilesResponse(response).file
