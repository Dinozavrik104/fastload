from fastload.chunker import chunked_csv_reader, chunked_excel_reader
from fastload.detectors import detect_encoding, detect_delimiter


def test_chunked_csv_reader_basic(tmp_path):
    content = "name,age\nAlice,30\nBob,25\nCharlie,35"
    file = tmp_path / "test.csv"
    file.write_text(content, encoding='utf-8')
    encoding = detect_encoding(file)
    delimiter = detect_delimiter(file, encoding)

    chunks = list(chunked_csv_reader(file, encoding, delimiter, chunk_size=2))
    assert len(chunks) == 2
    assert len(chunks[0]) == 2
    assert chunks[0][0]['name'] == 'Alice'
    assert chunks[1][0]['name'] == 'Charlie'


def test_chunked_csv_reader_no_header(tmp_path):
    content = "Alice,30\nBob,25"
    file = tmp_path / "test.csv"
    file.write_text(content, encoding='utf-8')
    encoding = detect_encoding(file)
    delimiter = detect_delimiter(file, encoding)

    chunks = list(chunked_csv_reader(file, encoding, delimiter, chunk_size=1, has_header=False))
    assert len(chunks) == 2
    row = chunks[0][0]
    assert row[0] == 'Alice'  # type: ignore


def test_chunked_excel_reader_basic(tmp_path):
    import openpyxl
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Sheet1"
    ws['A1'] = 'name'
    ws['B1'] = 'age'
    ws['A2'] = 'Alice'
    ws['B2'] = 30
    ws['A3'] = 'Bob'
    ws['B3'] = 25
    file = tmp_path / "test.xlsx"
    wb.save(file)

    chunks = list(chunked_excel_reader(file, sheet_name='Sheet1', chunk_size=1))
    assert len(chunks) == 2
    assert chunks[0][0]['name'] == 'Alice'
    assert chunks[1][0]['name'] == 'Bob'


def test_chunked_excel_reader_treats_first_row_as_header(tmp_path):
    import openpyxl
    wb = openpyxl.Workbook()
    ws = wb.active
    ws['A1'] = 'Alice'
    ws['B1'] = 30
    ws['A2'] = 'Bob'
    ws['B2'] = 25
    file = tmp_path / "test.xlsx"
    wb.save(file)

    chunks = list(chunked_excel_reader(file, chunk_size=1))
    assert len(chunks) == 1
    assert chunks[0][0].get('Alice') == 'Bob'