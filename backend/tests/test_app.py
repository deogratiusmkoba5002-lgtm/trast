from app import create_app


def test_health():
    response = create_app().test_client().get("/api/health")
    assert response.get_json() == {"status": "ok"}


def test_landing_page():
    response = create_app().test_client().get("/")
    assert response.status_code == 200
    assert b"TRAST" in response.data
