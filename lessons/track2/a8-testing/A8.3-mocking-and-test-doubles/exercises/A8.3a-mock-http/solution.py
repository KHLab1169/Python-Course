# --- github.py ---
import requests

API = "https://api.github.com/users/"


def get_user(username, timeout=5):
    """Return the user's public profile as a dict, or None on timeout or 404."""
    try:
        response = requests.get(API + username, timeout=timeout)
    except requests.Timeout:
        return None
    if response.status_code == 404:
        return None
    response.raise_for_status()
    data = response.json()
    return {"login": data["login"], "repos": data["public_repos"]}


# --- test_github.py ---
from unittest.mock import Mock, patch

import pytest
import requests

from github import get_user


def fake_response(status=200, payload=None):
    response = Mock(status_code=status)
    response.json.return_value = payload or {}
    if status >= 400:
        response.raise_for_status.side_effect = requests.HTTPError(str(status))
    return response


# Patch the name where it is looked up: github.requests.get
@patch("github.requests.get")
def test_success(mock_get):
    mock_get.return_value = fake_response(payload={"login": "octocat", "public_repos": 8})
    assert get_user("octocat") == {"login": "octocat", "repos": 8}
    mock_get.assert_called_once_with("https://api.github.com/users/octocat", timeout=5)


@patch("github.requests.get")
def test_timeout_returns_none(mock_get):
    mock_get.side_effect = requests.Timeout
    assert get_user("slowpoke", timeout=1) is None
    mock_get.assert_called_once_with("https://api.github.com/users/slowpoke", timeout=1)


@patch("github.requests.get")
def test_not_found_returns_none(mock_get):
    mock_get.return_value = fake_response(status=404)
    assert get_user("ghost") is None


@patch("github.requests.get")
def test_server_error_raises(mock_get):
    mock_get.return_value = fake_response(status=500)
    with pytest.raises(requests.HTTPError):
        get_user("octocat")