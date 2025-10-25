import pytest
from unittest.mock import patch, Mock
from infrastructure.http.http_client import HttpClient
from infrastructure.errors import HttpClientError

TEST_URL = "https://example.com"


class TestHttpClient:
    def test_get_success(self):
        """Test that HttpClient.get returns the response text on success"""
        client = HttpClient(timeout=5)

        mock_response = Mock()
        mock_response.raise_for_status.return_value = None
        mock_response.text = "<html>OK</html>"

        with patch("infrastructure.http.http_client.requests.get", return_value=mock_response) as mock_get:
            result = client.get(TEST_URL)
            assert result == "<html>OK</html>"
            mock_get.assert_called_once_with(TEST_URL, headers=client.headers, timeout=5)

    def test_get_http_error(self):
        """Test that HttpClient.get raises HttpClientError on RequestException"""
        client = HttpClient()

        with patch(
            "infrastructure.http.http_client.requests.get",
            side_effect=Exception("Network error")
        ):
            with pytest.raises(HttpClientError) as e:
                client.get(TEST_URL)
            assert "failure for UR" in str(e.value)

    def test_custom_headers(self):
        """Test that custom headers are passed to requests.get"""
        custom_headers = {"User-Agent": "CustomAgent/1.0"}
        client = HttpClient(headers=custom_headers)

        mock_response = Mock()
        mock_response.raise_for_status.return_value = None
        mock_response.text = "OK"

        with patch("infrastructure.http.http_client.requests.get", return_value=mock_response) as mock_get:
            result = client.get(TEST_URL)
            assert result == "OK"
            mock_get.assert_called_once_with(TEST_URL, headers=custom_headers, timeout=10)

    def test_default_headers(self):
        """Test that default User-Agent is used when no headers are provided"""
        client = HttpClient()

        mock_response = Mock()
        mock_response.raise_for_status.return_value = None
        mock_response.text = "OK"

        with patch("infrastructure.http.http_client.requests.get", return_value=mock_response) as mock_get:
            client.get(TEST_URL)
            assert mock_get.call_args.kwargs["headers"]["User-Agent"] == "Mozilla/5.0 (compatible; WoolScraper/1.0)"
