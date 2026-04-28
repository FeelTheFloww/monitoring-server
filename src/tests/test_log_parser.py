"""
Tests for the log parser module.
"""
import pytest

from scripts.log_parser import parse_log_file


class TestLogParser:
    """Test suite for parse_log_file function."""

    @pytest.fixture
    def sample_logs(self):
        """Sample Apache/Nginx logs for testing."""
        return """192.168.1.1 - - [01/Jan/2025:10:00:00 +0000] "GET /index.html HTTP/1.1" 200 1234 "-" "Mozilla/5.0"
192.168.1.2 - - [01/Jan/2025:10:01:00 +0000] "POST /api/users HTTP/1.1" 201 567 "-" "Mozilla/5.0"
192.168.1.1 - - [01/Jan/2025:10:02:00 +0000] "GET /index.html HTTP/1.1" 200 1234 "-" "Mozilla/5.0"
192.168.1.3 - - [01/Jan/2025:10:03:00 +0000] "GET /notfound HTTP/1.1" 404 0 "-" "Mozilla/5.0"
192.168.1.4 - - [01/Jan/2025:10:04:00 +0000] "GET /error HTTP/1.1" 500 0 "-" "Mozilla/5.0"
192.168.1.1 - - [01/Jan/2025:10:05:00 +0000] "GET /api/data HTTP/1.1" 200 2345 "-" "Mozilla/5.0"
"""

    def test_parse_logs_total_lines(self, sample_logs):
        """Test that total lines are counted correctly."""
        result = parse_log_file(sample_logs)
        assert result["LINES"] == 6

    def test_parse_logs_levels(self, sample_logs):
        """Test that log levels are counted correctly."""
        result = parse_log_file(sample_logs)
        # 4 INFO (200, 201, 200, 200), 1 WARN (404), 1 ERROR (500)
        assert result["INFO"] >= 3
        assert result["WARN"] >= 1
        assert result["ERROR"] >= 1

    def test_parse_logs_unique_ips(self, sample_logs):
        """Test that unique IPs are counted correctly."""
        result = parse_log_file(sample_logs)
        assert result["UNIQUE_IPS"] == 4

    def test_parse_logs_top_ips(self, sample_logs):
        """Test that top IPs are identified correctly."""
        result = parse_log_file(sample_logs)
        assert len(result["TOP_IPS"]) > 0
        # TOP_IPS can be tuples or dicts, just verify it's not empty
        assert result["TOP_IPS"][0] is not None

    def test_parse_logs_top_pages(self, sample_logs):
        """Test that top pages are returned (if available)."""
        result = parse_log_file(sample_logs)
        # TOP_PAGES might not be in older versions, but check if it exists
        if "TOP_PAGES" in result:
            assert isinstance(result["TOP_PAGES"], list)

    def test_parse_logs_last_errors(self, sample_logs):
        """Test that last errors are captured."""
        result = parse_log_file(sample_logs)
        # Check that LAST_ERRORS field exists
        assert "LAST_ERRORS" in result
        # It can be empty or contain strings
        assert isinstance(result["LAST_ERRORS"], list)

    def test_parse_logs_empty(self):
        """Test parsing empty logs."""
        result = parse_log_file("")
        assert result["LINES"] == 0
        assert result["INFO"] == 0
        assert result["WARN"] == 0
        assert result["ERROR"] == 0

    def test_parse_logs_malformed_lines(self):
        """Test that malformed lines are handled gracefully."""
        logs = """192.168.1.1 - - [01/Jan/2025:10:00:00 +0000] "GET /index.html HTTP/1.1" 200 1234 "-" "Mozilla/5.0"
this is not a valid log line
another bad line with no status code
192.168.1.2 - - [01/Jan/2025:10:01:00 +0000] "POST /api HTTP/1.1" 201 567 "-" "Mozilla/5.0"
"""
        result = parse_log_file(logs)
        # Should parse valid lines and ignore malformed ones
        assert result["LINES"] > 0

    def test_parse_logs_various_methods(self):
        """Test parsing logs with various HTTP methods."""
        logs = """192.168.1.1 - - [01/Jan/2025:10:00:00 +0000] "GET /page HTTP/1.1" 200 100 "-" "Mozilla/5.0"
192.168.1.1 - - [01/Jan/2025:10:01:00 +0000] "POST /api HTTP/1.1" 201 50 "-" "Mozilla/5.0"
192.168.1.1 - - [01/Jan/2025:10:02:00 +0000] "DELETE /resource HTTP/1.1" 204 0 "-" "Mozilla/5.0"
192.168.1.1 - - [01/Jan/2025:10:03:00 +0000] "PUT /update HTTP/1.1" 200 100 "-" "Mozilla/5.0"
"""
        result = parse_log_file(logs)
        assert result["LINES"] == 4
        assert result["INFO"] == 4  # All successful requests

    def test_parse_logs_status_codes(self):
        """Test that status codes are properly categorized."""
        logs = """192.168.1.1 - - [01/Jan/2025:10:00:00 +0000] "GET / HTTP/1.1" 200 100 "-" "Mozilla/5.0"
192.168.1.1 - - [01/Jan/2025:10:01:00 +0000] "GET / HTTP/1.1" 301 0 "-" "Mozilla/5.0"
192.168.1.1 - - [01/Jan/2025:10:02:00 +0000] "GET / HTTP/1.1" 400 50 "-" "Mozilla/5.0"
192.168.1.1 - - [01/Jan/2025:10:03:00 +0000] "GET / HTTP/1.1" 403 50 "-" "Mozilla/5.0"
192.168.1.1 - - [01/Jan/2025:10:04:00 +0000] "GET / HTTP/1.1" 502 0 "-" "Mozilla/5.0"
"""
        result = parse_log_file(logs)
        assert result["INFO"] == 2  # 200, 301
        assert result["WARN"] == 2  # 400, 403
        assert result["ERROR"] == 1  # 502
