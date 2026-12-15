def test_list_activities(client, activity_data):
    # Arrange
    expected_activities = activity_data

    # Act
    response = client.get("/activities")

    # Assert
    assert response.status_code == 200
    assert response.json() == expected_activities


def test_signup_adds_participant(client, activity_data):
    # Arrange
    email = "new+student@example.com"

    # Act
    response = client.post("/activities/Chess%20Club/signup", params={"email": email})

    # Assert
    assert response.status_code == 200
    assert response.json()["message"] == f"Signed up {email} for Chess Club"
    assert activity_data["Chess Club"]["participants"] == [
        "first@example.com",
        "second@example.com",
        email,
    ]
    assert activity_data["Art Club"]["participants"] == ["first@example.com"]


def test_signup_rejects_duplicate_participant(client, activity_data):
    # Arrange
    email = "first@example.com"

    # Act
    response = client.post("/activities/Chess%20Club/signup", params={"email": email})

    # Assert
    assert response.status_code == 400
    assert response.json()["detail"] == "Student already signed up for this activity"
    assert activity_data["Chess Club"]["participants"] == [
        "first@example.com",
        "second@example.com",
    ]


def test_signup_unknown_activity_returns_not_found(client, activity_data):
    # Arrange
    email = "new@example.com"

    # Act
    response = client.post("/activities/Unknown/signup", params={"email": email})

    # Assert
    assert response.status_code == 404
    assert response.json()["detail"] == "Activity not found"
    assert activity_data["Chess Club"]["participants"] == [
        "first@example.com",
        "second@example.com",
    ]


def test_signup_without_email_returns_validation_error(client, activity_data):
    # Arrange
    signup_url = "/activities/Chess%20Club/signup"

    # Act
    response = client.post(signup_url)

    # Assert
    assert response.status_code == 422
    assert activity_data["Chess Club"]["participants"] == [
        "first@example.com",
        "second@example.com",
    ]
