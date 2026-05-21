from deps_el_chyn.domain.exceptions import BaseExtractionPluginException

__all__ = [
    "FindDocumentFileError",
    "TableDetectionError",
    "OMRExtractionError",
    "NERExtractionError",
]


class FindDocumentFileError(BaseExtractionPluginException):
    code = "find_document_file_error"


class TableDetectionError(BaseExtractionPluginException):
    code = "table_detection_error"


class OMRExtractionError(BaseExtractionPluginException):
    code = "omr_extraction_error"


class NERExtractionError(BaseExtractionPluginException):
    code = "ner_extraction_error"


class FindDocumentLayoutError(BaseExtractionPluginException):
    code = "find_document_layout_error"
