import pytest
from unittest.mock import patch
from app import app

@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client

# Test valid product query
@patch("app.query_agent")
def test_valid_query(mock_agent, client):

    mock_agent.return_value = {
        "agent": "ecommerce-agent",
        "conversation_id": "test-conversation-123",
        "response": "I recommend the ProBook Laptop."
    }

    response = client.post(
        "/api/chat",
        json={
            "message": "Recommend a laptop for university students."
        }
    )

    assert response.status_code == 200

    data = response.get_json()

    assert data["agent"] == mock_agent.return_value["agent"]
    assert data["conversation_id"] == mock_agent.return_value["conversation_id"]
    assert data["response"] == mock_agent.return_value["response"]

# Test missing message
def test_missing_message(client):

    response = client.post("/api/chat", json={})

    assert response.status_code == 400


# Test empty message
def test_empty_message(client):

    response = client.post(
        "/api/chat",
        json={"message": ""}
    )

    assert response.status_code == 400


# Test invalid message type
def test_invalid_message_type(client):

    response = client.post(
        "/api/chat",
        json={"message": 123}
    )

    assert response.status_code == 400


# Test malformed JSON
def test_malformed_json(client):

    response = client.post(
        "/api/chat",
        data='{"message":',
        content_type="application/json"
    )

    assert response.status_code == 400


# Test Azure Foundry service failure
@patch("app.query_agent")
def test_agent_failure(mock_agent, client):

    mock_agent.side_effect = Exception("Azure service unavailable")

    response = client.post(
        "/api/chat",
        json={"message": "Recommend a laptop"}
    )

    assert response.status_code == 500