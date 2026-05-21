__all__ = [
    "BaseExtractionPluginException",
    "IllegalArgument",
    "ExtractionPluginAttachmentError",
    "FindUnifiedDataError",
    "SaveExtractedDataError",
    "BusinessException",
]


class BaseExtractionPluginException(Exception):
    code = "extraction_plugin_exception"


class BusinessException(BaseExtractionPluginException):
    code = "business_exception"


class FindUnifiedDataError(BaseExtractionPluginException):
    code = "find_unified_data_error"


class SaveExtractedDataError(BaseExtractionPluginException):
    code = "save_extracted_data_error"


class ExtractionPluginAttachmentError(BaseExtractionPluginException):
    code = "extraction_plugin_attachment_error"


class IllegalArgument(BaseExtractionPluginException):
    code = "illegal_argument"
