class FastloadError(Exception):
    """Base exception for fastload library."""

class EncodingDetectionError(FastloadError):
    """Raised when encoding cannot be detected."""

class DelimiterDetectionError(FastloadError):
    """Raised when CSV delimiter cannot be detected."""

class UnsupportedFileFormatError(FastloadError):
    """Raised when file format is not supported."""