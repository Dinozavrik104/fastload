"""
fastload – efficient chunked loader for large CSV and Excel files.
"""

from .core import load_csv, load_excel, load_file
from .exceptions import (
    FastloadError,
    EncodingDetectionError,
    DelimiterDetectionError,
    UnsupportedFileFormatError,
)

__version__ = "0.1.0"
__all__ = [
    "load_csv",
    "load_excel",
    "load_file",
    "FastloadError",
    "EncodingDetectionError",
    "DelimiterDetectionError",
    "UnsupportedFileFormatError",
]