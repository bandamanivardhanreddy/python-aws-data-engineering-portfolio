def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_create_customer_and_order(client):
    customer_response = client.post(
        "/customers",
        json={"email": "candidate@example.com", "full_name": "Portfolio Candidate"},
    )
    assert customer_response.status_code == 201
    customer_id = customer_response.json()["id"]

    order_response = client.post(
        "/orders",
        json={"customer_id": customer_id, "total_amount": "125.50"},
    )
    assert order_response.status_code == 201
    assert order_response.json()["status"] == "CREATED"


def test_duplicate_customer_email_returns_conflict(client):
    payload = {"email": "duplicate@example.com", "full_name": "First User"}
    assert client.post("/customers", json=payload).status_code == 201
    assert client.post("/customers", json=payload).status_code == 409
