import pytest
from src.api_client import APIClient


@pytest.fixture(scope="module")
def api_client():
    client = APIClient(base_url="http://localhost:5000",
                       debug=True)  # use dummy server
    yield client
    client.close()
