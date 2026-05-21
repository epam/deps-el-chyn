from enum import StrEnum


class ContentDispositions(StrEnum):
    INLINE = "inline"
    ATTACHMENT = "attachment"


class ResponseHeaders(StrEnum):
    CONTENT_DISPOSITION = "content-disposition"
