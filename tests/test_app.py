from app import app


def test_home_page_loads():
    # Flask's test client opens the page without starting a browser.
    client = app.test_client()
    response = client.get("/")

    assert response.status_code == 200
    assert b"FocusFlow" in response.data
    assert b"Focus Timer" in response.data
