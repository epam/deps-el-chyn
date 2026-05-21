import os
from http import HTTPStatus
from io import BytesIO
from typing import Optional

from deps_el_chyn.extras.rest_client import BaseRESTClient
from deps_el_chyn.extras.storage import FileStorageRequestError

__all__ = ["FileStorageProxy"]

DEFAULT_STORAGE = "FILE_STORAGE"


class FileStorageProxy(BaseRESTClient):
    def __init__(
        self,
        base_url: str,
        storage: str = DEFAULT_STORAGE,
        api_key: Optional[str] = None,
        access_token: Optional[str] = None,
    ) -> None:
        self._storage = storage
        super().__init__(base_url=base_url, api_key=api_key, access_token=access_token)

    def upload_content(self, file_path: str, content: bytes) -> str:
        file_path, filename = os.path.split(file_path)
        file = {"file": (filename, BytesIO(content))}

        response = self._session.post(
            self._get_url(file_path),
            files=file,
            data={"replaceIfExists": True, "storage": self._storage},
            timeout=60,
            verify=False,
        )

        if response.status_code != HTTPStatus.OK:
            raise FileStorageRequestError(response.content)

        return response.json()["path"]

    def download_content(self, file_path: str) -> bytes:
        response = self._session.get(
            self._get_url(file_path),
            params={"storage": self._storage},
            timeout=60,
            verify=False,
        )
        if response.status_code != HTTPStatus.OK:
            raise FileStorageRequestError(response.content)

        return response.content

    def _get_url(self, file_path: str) -> str:
        return "/".join((self._base_url, "file", file_path)).rstrip("/")
