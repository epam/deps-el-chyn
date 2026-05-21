__all__ = ["OCREngineNotFoundError", "OCRError"]


class OCRServiceError(Exception):
    pass


class OCRError(OCRServiceError):
    pass


class OCREngineNotFoundError(OCRServiceError):
    pass
