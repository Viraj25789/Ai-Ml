import pytest

from app import app


@pytest.fixture
def client():
    app.config.update(TESTING=True, SECRET_KEY="test-session-secret")
    with app.test_client() as test_client:
        yield test_client


def get_session_token(client):
    with client.session_transaction() as session:
        return session["_csrf_token"]


def test_dashboard_renders_csrf_tokens_in_all_post_forms(client):
    response = client.get("/")
    token = get_session_token(client)

    assert response.status_code == 200
    assert response.get_data(as_text=True).count(
        f'value="{token}"'
    ) == 3


def test_customer_search_rejects_missing_csrf_token(client):
    response = client.post("/", data={"user_id": "101"})

    assert response.status_code == 400
    assert b"security token" in response.data


def test_dataset_upload_rejects_missing_csrf_token(client):
    response = client.post("/upload", data={})

    assert response.status_code == 400
    assert b"security token" in response.data


def test_customer_search_accepts_valid_session_csrf_token(client):
    client.get("/")
    token = get_session_token(client)

    response = client.post(
        "/",
        data={"csrf_token": token, "user_id": "101"},
    )

    assert response.status_code == 200


def test_dataset_upload_checks_token_before_file_validation(client):
    client.get("/")
    token = get_session_token(client)

    response = client.post("/upload", data={"csrf_token": token})

    assert response.status_code == 400
    assert b"Please choose a CSV file" in response.data
