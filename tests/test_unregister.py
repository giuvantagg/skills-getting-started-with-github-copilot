def test_unregister_removes_only_the_selected_participant(client, activity_data):
    # Arrange
    email = "first@example.com"

    # Act
    response = client.delete("/activities/Chess%20Club/signup", params={"email": email})

    # Assert
    assert response.status_code == 200
    assert activity_data["Chess Club"]["participants"] == ["second@example.com"]
    assert activity_data["Art Club"]["participants"] == [email]


def test_unregister_unknown_activity_returns_not_found(client):
    # Arrange
    email = "first@example.com"

    # Act
    response = client.delete("/activities/Unknown/signup", params={"email": email})

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"


def test_unregister_unknown_participant_returns_not_found(client, activity_data):
    # Arrange
    email = "missing@example.com"

    # Act
    response = client.delete("/activities/Chess%20Club/signup", params={"email": email})

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == "Student not signed up for this activity"
    assert activity_data["Chess Club"]["participants"] == [
        "first@example.com",
        "second@example.com",
    ]
