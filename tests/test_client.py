from unittest.mock import Mock

from intervals_icu_client import IntervalsClient


def test_post_activity_message_sends_content():
    client = IntervalsClient(athlete_id="i123", api_key="secret")
    response = Mock()
    response.raise_for_status.return_value = None
    response.content = b'{"id": "message-1"}'
    response.json.return_value = {"id": "message-1"}
    client._session.request = Mock(return_value=response)

    result = client.post_activity_message("activity-123", "Felt great today!")

    client._session.request.assert_called_once_with(
        "POST",
        "https://intervals.icu/api/v1/activity/activity-123/messages",
        json={"content": "Felt great today!"},
        timeout=30,
    )
    assert result == {"id": "message-1"}
