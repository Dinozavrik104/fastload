from fastload.detectors import detect_encoding, detect_delimiter


def test_detect_encoding(tmp_path):
    content = "hello world".encode('utf-8')
    file = tmp_path / "test.csv"
    file.write_bytes(content)
    encoding = detect_encoding(file)
    # chardet может вернуть 'ascii' или 'utf-8' – оба допустимы
    assert encoding.lower() in ('utf-8', 'ascii')


def test_detect_delimiter(tmp_path):
    content = "a,b,c\n1,2,3"
    file = tmp_path / "test.csv"
    file.write_text(content, encoding='utf-8')
    delim = detect_delimiter(file, 'utf-8')
    assert delim == ','