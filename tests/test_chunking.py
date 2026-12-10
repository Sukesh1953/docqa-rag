import pytest
from src.chunking import chunk_text


def test_basic_overlap():
    chunks = chunk_text("abcdefghijklmnopqrstuvwxy", 10, 3)
    assert chunks == ["abcdefghij", "hijklmnopq", "opqrstuvwx", "vwxy"]


def test_overlap_too_large():
    with pytest.raises(ValueError):
        chunk_text("abc", 5, 5)


def test_empty_string():
    assert chunk_text("", 10, 3) == []


def test_text_shorter_than_chunk():
    assert chunk_text("abc", 10, 3) == ["abc"]

def test_no_redundant_tail_chunk():
    assert chunk_text("abcdefghij", 10, 3) == ["abcdefghij"]
    assert chunk_text("abcdefghijklmnopq", 10, 3) == ["abcdefghij", "hijklmnopq"]