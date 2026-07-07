import csv
from pathlib import Path
from typing import Iterator, Dict, Any, Optional, List

from openpyxl import load_workbook

from .utils import row_to_dict
from .progress import iter_with_progress


def chunked_csv_reader(
    filepath: Path,
    encoding: str,
    delimiter: str,
    chunk_size: int,
    has_header: bool = True,
    progress: bool = True,
) -> Iterator[List[Dict[str, Any]]]:
    """
    Yield chunks of rows as list of dicts.
    """
    with open(filepath, 'r', encoding=encoding) as f:
        reader = csv.reader(f, delimiter=delimiter)
        headers = None
        if has_header:
            headers = next(reader)

        chunk = []
        iterator = iter_with_progress(reader, desc="CSV chunks", total=None) if progress else reader

        for row in iterator:
            if headers:
                chunk.append(row_to_dict(headers, row))
            else:
                chunk.append(row)
            if len(chunk) >= chunk_size:
                yield chunk
                chunk = []
        if chunk:
            yield chunk


def chunked_excel_reader(
    filepath: Path,
    sheet_name: Optional[str] = None,
    chunk_size: int = 10000,
    progress: bool = True,
) -> Iterator[List[Dict[str, Any]]]:
    """
    Yield chunks from Excel sheet.
    """
    wb = load_workbook(filepath, read_only=True, data_only=True)
    try:
        ws = wb[sheet_name] if sheet_name else wb.active

        headers = [str(ws.cell(row=1, column=col).value) for col in range(1, ws.max_column + 1)]

        total_rows = ws.max_row - 1
        iterator = ws.iter_rows(min_row=2, values_only=True)
        if progress:
            iterator = iter_with_progress(iterator, desc="Excel rows", total=total_rows)

        chunk = []
        for row in iterator:
            if headers:
                row_dict = {headers[i]: row[i] for i in range(len(headers)) if i < len(row)}
                chunk.append(row_dict)
            else:
                chunk.append(row)
            if len(chunk) >= chunk_size:
                yield chunk
                chunk = []
        if chunk:
            yield chunk
    finally:
        wb.close()