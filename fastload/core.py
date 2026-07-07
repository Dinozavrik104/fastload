from pathlib import Path
from typing import Optional, Iterator, Dict, Any, List, Union

from .detectors import detect_encoding, detect_delimiter
from .chunker import chunked_csv_reader, chunked_excel_reader
from .exceptions import UnsupportedFileFormatError


def load_csv(
    filepath: Union[str, Path],
    chunk_size: int = 10000,
    encoding: Optional[str] = None,
    delimiter: Optional[str] = None,
    has_header: bool = True,
    progress: bool = True,
) -> Iterator[List[Dict[str, Any]]]:
    """
    Load a CSV file in chunks.

    Args:
        filepath: path to CSV file
        chunk_size: number of rows per chunk
        encoding: if None, auto-detect
        delimiter: if None, auto-detect
        has_header: whether first row is header
        progress: show progress bar

    Yields:
        List of dicts (or lists if no header) per chunk.
    """
    filepath = Path(filepath)
    if not filepath.exists():
        raise FileNotFoundError(f"File not found: {filepath}")

    if encoding is None:
        encoding = detect_encoding(filepath)

    if delimiter is None:
        delimiter = detect_delimiter(filepath, encoding)

    yield from chunked_csv_reader(
        filepath, encoding, delimiter, chunk_size, has_header, progress
    )


def load_excel(
    filepath: Union[str, Path],
    sheet_name: Optional[str] = None,
    chunk_size: int = 10000,
    progress: bool = True,
) -> Iterator[List[Dict[str, Any]]]:
    """
    Load an Excel file (.xlsx) in chunks.

    Args:
        filepath: path to Excel file
        sheet_name: name or index (0-based) of sheet; None means active sheet
        chunk_size: number of rows per chunk
        progress: show progress bar

    Yields:
        List of dicts per chunk.
    """
    filepath = Path(filepath)
    if not filepath.exists():
        raise FileNotFoundError(f"File not found: {filepath}")

    if filepath.suffix.lower() not in ('.xlsx', '.xlsm'):
        raise UnsupportedFileFormatError("Only .xlsx and .xlsm are supported")

    yield from chunked_excel_reader(filepath, sheet_name, chunk_size, progress)


def load_file(
    filepath: Union[str, Path],
    **kwargs,
) -> Iterator[List[Dict[str, Any]]]:
    """
    Automatically detect file type (CSV or Excel) and load in chunks.
    """
    filepath = Path(filepath)
    suffix = filepath.suffix.lower()
    if suffix in ('.csv', '.tsv'):          # <-- .txt удалён
        return load_csv(filepath, **kwargs)
    elif suffix in ('.xlsx', '.xlsm'):
        return load_excel(filepath, **kwargs)
    else:
        raise UnsupportedFileFormatError(f"Unsupported file extension: {suffix}")