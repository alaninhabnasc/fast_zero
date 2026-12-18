
from fast_zero.app import read_root, read_html


def test_read_root():
    assert read_root() == {"message": "Olá Mundo!"}


def test_read_html():
    assert "<h1>Olá Mundo!</h1>" in read_html()
