from http import HTTPStatus
from typing import Iterable, Optional, Tuple

from deps_unified_data import Cell, Table, UnifiedData
from deps_unified_data.serializers import SerializedCell, SerializedUnifiedData

from deps_el_chyn.domain.exceptions import FindUnifiedDataError
from deps_el_chyn.extras.rest_client import BaseRESTClient

__all__ = ["UnifierProxy"]


class UnifierProxy(BaseRESTClient):
    def __init__(
        self,
        base_url: str,
        api_key: Optional[str] = None,
        table_row_chunk_size: int = 1000,
        table_column_chunk_size: int = 100,
    ):
        super().__init__(base_url, api_key=api_key)

        self._row_chunk_size = table_row_chunk_size
        self._column_chunk_size = table_column_chunk_size

    def find_unified_data(self, document_id: int) -> UnifiedData:
        url = f"{self._base_url}/unified_data/{document_id}"

        response = self._session.get(url, timeout=60, verify=False)

        if response.status_code != HTTPStatus.OK:
            raise FindUnifiedDataError(response.content)

        return SerializedUnifiedData.model_validate(response.json()).to_model()

    def get_cells(self, document_id: int, table: Table) -> Iterable[Cell]:
        for first_row in range(0, table.max_row, self._row_chunk_size):
            last_row = first_row + self._row_chunk_size - 1
            for first_column in range(0, table.max_column, self._column_chunk_size):
                last_column = first_column + self._column_chunk_size - 1
                yield from self.get_cells_in_range(
                    document_id=document_id,
                    table_id=table.id.value,
                    cells_range=(
                        first_row,
                        last_row if last_row < table.max_row else table.max_row - 1,
                        first_column,
                        last_column
                        if last_column < table.max_column
                        else table.max_column - 1,
                    ),
                )

    def get_cells_in_range(
        self, document_id: int, table_id: str, cells_range: Tuple[int, int, int, int]
    ) -> Iterable[Cell]:
        url = f"{self._base_url}/unified_data/{document_id}/tables/{table_id}/cells"

        first_row, last_row, first_column, last_column = cells_range

        response = self._session.get(
            url,
            params={
                "firstRow": first_row,
                "lastRow": last_row,
                "firstColumn": first_column,
                "lastColumn": last_column,
            },
            timeout=60,
            verify=False,
        )

        if response.status_code != HTTPStatus.OK:
            raise FindUnifiedDataError(response.content)

        return [
            SerializedCell.model_validate(raw_cell).to_model()
            for raw_cell in response.json()
        ]
