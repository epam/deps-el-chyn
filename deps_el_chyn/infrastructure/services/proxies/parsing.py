from http import HTTPStatus

from deps_document_layout.model import DocumentLayout
from deps_document_layout.serializers.document_layout import SerializedDocumentLayout

from deps_el_chyn.extras.rest_client import BaseRESTClient

from .exceptions import FindDocumentLayoutError

__all__ = ["ParsingProxy"]


class ParsingProxy(BaseRESTClient):
    def get_document_layout(
        self, document_id: int, tenant_id: str, parsing_type: str, features: list[str]
    ) -> DocumentLayout:
        params = {"parsingType": parsing_type, "features": features}
        url = f"{self._base_url}/document-layout/{document_id}"

        response = self._session.get(url, timeout=60, verify=False, params=params)

        if response.status_code != HTTPStatus.OK:
            raise FindDocumentLayoutError(response.content)

        return SerializedDocumentLayout(**response.json()).to_model(tenant_id)
