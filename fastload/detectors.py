import chardet
from pathlib import Path

from .exceptions import EncodingDetectionError, DelimiterDetectionError


def detect_encoding(filepath: Path, sample_size: int = 65536) -> str:
    """Detect file encoding by reading a sample."""
    with open(filepath, 'rb') as f:
        raw = f.read(sample_size)
    result = chardet.detect(raw)
    encoding = result.get('encoding')
    if not encoding:
        raise EncodingDetectionError("Could not detect encoding")
    return encoding


def detect_delimiter(filepath: Path, encoding: str, sample_lines: int = 5) -> str:
    """Detect CSV delimiter by trying common separators."""
    common_delimiters = [',', ';', '\t', '|']
    with open(filepath, 'r', encoding=encoding) as f:
        sample = ''.join(f.readline() for _ in range(sample_lines))

    delimiter_counts = {}
    for delim in common_delimiters:
        count = sample.count(delim)
        if count > 0:
            delimiter_counts[delim] = count

    if not delimiter_counts:
        raise DelimiterDetectionError("Could not detect delimiter")

    return max(delimiter_counts, key=delimiter_counts.get)