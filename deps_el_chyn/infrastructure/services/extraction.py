from math import ceil
from typing import Generator, Optional

from deps_extracted_data import ExtractedData, Table, TableCell, TableList
from deps_message_flow.events.publisher import DomainEventPublisher

from deps_el_chyn.domain.interfaces import IDocumentExtractor

from .proxies import ExtractionProxy

__all__ = ["ExtractionService"]


class ExtractionService:
    AGGREGATE_TYPE = "ExtractedData"

    def __init__(
        self,
        extraction_proxy: ExtractionProxy,
        document_extractor: IDocumentExtractor,
        domain_event_publisher: DomainEventPublisher,
        rows_per_table_chunk: int = 100,
    ):
        self._extraction_proxy = extraction_proxy
        self._document_extractor = document_extractor
        self._domain_event_publisher = domain_event_publisher
        self._rows_per_table_chunk = rows_per_table_chunk

    def extract_document(
        self,
        document_id: int,
        language: Optional[str] = None,
        engine: Optional[str] = None,
    ) -> None:
        try:
            extracted_data = self._document_extractor.extract(
                document_id=document_id, language=language, engine=engine
            )
        except Exception as error:
            self._document_extractor.plugin.finalize()
            raise error
        else:
            self.save_extracted_data(extracted_data)
            self._publish_events(extracted_data)

    def save_extracted_data(self, extracted_data: ExtractedData) -> None:
        table_list_fields = self._remove_table_list_fields(extracted_data)

        self._extraction_proxy.save_extracted_data(extracted_data)

        if table_list_fields:
            self._save_table_list_fields(extracted_data.document_id, table_list_fields)

    def _save_table_list_fields(
        self, document_id: int, table_list_fields: list[TableList]
    ) -> None:
        for table_list_field in table_list_fields:
            for list_index, table in enumerate(table_list_field.data.elements):
                self._save_table(
                    document_id, table_list_field.field_code, table, list_index
                )

    def _save_table(
        self,
        document_id: int,
        field_code: str,
        table: Table,
        list_index: Optional[int] = None,
    ) -> None:
        self._extraction_proxy.save_table_info(
            document_id, field_code, table, list_index
        )

        for start_position, cells in self._gen_cell_chunks(table):
            self._extraction_proxy.save_table_chunk(
                document_id, field_code, cells, start_position, list_index
            )

    def _gen_cell_chunks(
        self, table: Table
    ) -> Generator[tuple[int, list[TableCell]], None, None]:
        chunk_size = self._rows_per_table_chunk * len(table.columns)
        chunk_count = ceil(len(table.cells) / chunk_size)

        cells = table.cells

        for chunk_number in range(chunk_count):
            yield chunk_number * chunk_size, cells[:chunk_size]

            cells = cells[chunk_size:]

    @staticmethod
    def _remove_table_list_fields(extracted_data: ExtractedData) -> list[TableList]:
        table_list_fields = extracted_data.table_list_fields.copy()
        extracted_data.delete_fields_by_code(
            [field.field_code for field in extracted_data.table_list_fields]
        )

        return table_list_fields

    def _publish_events(self, extracted_data: ExtractedData) -> None:
        self._domain_event_publisher.publish(
            self.AGGREGATE_TYPE, str(extracted_data.document_id), extracted_data.events
        )
