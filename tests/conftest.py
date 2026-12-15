from unittest.mock import patch

import pytest
from fastapi.testclient import TestClient

from src.app import activities, app


@pytest.fixture
def activity_data():
    test_activities = {
        "Chess Club": {
            "description": "Play chess",
            "schedule": "Fridays",
            "max_participants": 12,
            "participants": ["first@example.com", "second@example.com"],
        },
        "Art Club": {
            "description": "Make art",
            "schedule": "Mondays",
            "max_participants": 10,
            "participants": ["first@example.com"],
        },
    }
    with patch.dict(activities, test_activities, clear=True):
        yield activities


@pytest.fixture
def client(activity_data):
    with TestClient(app) as test_client:
        yield test_client
