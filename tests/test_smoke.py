from src.app.main import app


def test_title():
    assert app.title == 'Zero-Trust Agent Control Tower'
