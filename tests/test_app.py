import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


def test_index_route(client):
    response = client.get('/')
    assert response.status_code == 200
    # 非ASCII文字はバイトリテラルで検証できないため、titleタグで検証
    assert b'<title>' in response.data
    assert b'id="timer-display"' in response.data
    assert b'id="start-btn"' in response.data
    assert b'id="stop-btn"' in response.data
    assert b'id="reset-btn"' in response.data
