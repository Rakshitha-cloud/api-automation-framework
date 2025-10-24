def test_create_user(api_client):
    payload = {"name": "Test User", "email": "test@example.com"}
    response = api_client.post("/users", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data.get("name") == "Test User"
