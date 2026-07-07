import pytest
from fastload import load_csv, load_excel, load_file
from fastload.exceptions import UnsupportedFileFormatError


def test_load_csv_basic(tmp_path):
    content = "name,age\nAlice,30\nBob,25"
    file = tmp_path / "test.csv"
    file.write_text(content, encoding='utf-8')
    chunks = list(load_csv(file, chunk_size=1))
    assert len(chunks) == 2
    assert chunks[0][0]['name'] == 'Alice'


def test_load_excel_basic(tmp_path):
    import openpyxl
    wb = openpyxl.Workbook()
    ws = wb.active
    ws['A1'] = 'name'
    ws['B1'] = 'age'
    ws['A2'] = 'Alice'
    ws['B2'] = 30
    ws['A3'] = 'Bob'
    ws['B3'] = 25
    file = tmp_path / "test.xlsx"
    wb.save(file)

    chunks = list(load_excel(file, chunk_size=1))
    assert len(chunks) == 2
    assert chunks[0][0]['name'] == 'Alice'


def test_load_file_csv(tmp_path):
    content = "name,age\nAlice,30"
    file = tmp_path / "data.csv"
    file.write_text(content, encoding='utf-8')
    chunks = list(load_file(file))
    assert len(chunks) == 1
    assert chunks[0][0]['name'] == 'Alice'


def test_load_file_excel(tmp_path):
    import openpyxl
    wb = openpyxl.Workbook()
    ws = wb.active
    ws['A1'] = 'name'
    ws['B1'] = 'age'
    ws['A2'] = 'Alice'
    ws['B2'] = 30
    file = tmp_path / "data.xlsx"
    wb.save(file)

    chunks = list(load_file(file))
    assert len(chunks) == 1
    assert chunks[0][0]['name'] == 'Alice'


def test_load_file_unsupported(tmp_path):
    file = tmp_path / "data.txt"
    file.write_text("dummy")
    with pytest.raises(UnsupportedFileFormatError):
        list(load_file(file))