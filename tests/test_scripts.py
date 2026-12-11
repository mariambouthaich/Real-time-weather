import os
import sys
from unittest.mock import MagicMock, patch

import pytest
import requests

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

import api_request  # noqa: E402
import insert_records  # noqa: E402


def test_describe_weather_known_code():
    assert insert_records.describe_weather(0) == "Clear sky"
    assert insert_records.describe_weather(95) == "Thunderstorm"


def test_describe_weather_unknown_code():
    assert insert_records.describe_weather(1234) == "WMO code 1234"


def test_locations_are_valid_moroccan_coordinates():
    assert len(insert_records.LOCATIONS) >= 5
    for city, lat, lon in insert_records.LOCATIONS:
        assert city
        assert 27 < lat < 36
        assert -13 < lon < -1


@patch("api_request.time.sleep")
@patch("api_request.requests.get")
def test_fetch_data_retries_then_succeeds(mock_get, mock_sleep):
    ok = MagicMock()
    ok.json.return_value = {"current": {}}
    mock_get.side_effect = [requests.ConnectionError("boom"), ok]
    assert api_request.fetch_data("http://x") == {"current": {}}
    assert mock_get.call_count == 2
    mock_sleep.assert_called_once()


@patch("api_request.time.sleep")
@patch("api_request.requests.get", side_effect=requests.Timeout("slow"))
def test_fetch_data_raises_after_all_retries(mock_get, mock_sleep):
    with pytest.raises(requests.Timeout):
        api_request.fetch_data("http://x", retries=3)
    assert mock_get.call_count == 3
