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
        return (
            '192.168.1.1 - - [01/Jan/2025:10:00:00 +0000] "GET /index.html HTTP/1.1" 200 1234 "-" "Mozilla/5.0"\n'
            '192.168.1.2 - - [01/Jan/2025:10:01:00 +0000] "POST /api/users HTTP/1.1" 201 567 "-" "Mozilla/5.0"\n'
            '192.168.1.1 - - [01/Jan/2025:10:02:00 +0000] "GET /index.html HTTP/1.1" 200 1234 "-" "Mozilla/5.0"\n'
            '192.168.1.3 - - [01/Jan/2025:10:03:00 +0000] "GET /notfound HTTP/1.1" 404 0 "-" "Mozilla/5.0"\n'
            '192.168.1.3 - - [01/Jan/2025:10:04:00 +0000] "GET /notfound HTTP/1.1" 404 0 "-" "Mozilla/5.0"\n'
            '192.168.1.4 - - [01/Jan/2025:10:05:00 +0000] "GET /error HTTP/1.1" 500 0 "-" "Mozilla/5.0"\n'
            '192.168.1.1 - - [01/Jan/2025:10:06:00 +0000] "GET /api/data HTTP/1.1" 200 2345 "-" "Mozilla/5.0"\n'
        )

    def test_parse_logs_total_lines(self, sample_logs):
        """Test that total lines are counted correctly."""
        result = parse_log_file(sample_logs)
        assert result["LINES"] == 7

    def test_parse_logs_levels(self, sample_logs):
        """Test that log levels are counted correctly."""
        result = parse_log_file(sample_logs)
        # 4 INFO (200, 201, 200, 200), 2 WARN (404, 404), 1 ERROR (500)
        assert result["INFO"] == 4
        assert result["WARN"] == 2
        assert result["ERROR"] == 1

    def test_parse_logs_unique_ips(self, sample_logs):
        """Test that unique IPs are counted correctly."""
        result = parse_log_file(sample_logs)
        assert result["UNIQUE_IPS"] == 4

    def test_parse_logs_top_ips(self, sample_logs):
        """Test that top IPs are sorted by visit count."""
        result = parse_log_file(sample_logs)
        assert len(result["TOP_IPS"]) > 0
        # 192.168.1.1 appears 3 times → should be first
        top_ip, top_count = result["TOP_IPS"][0]
        assert top_ip == "192.168.1.1"
        assert top_count == 3

    def test_parse_logs_top_pages(self, sample_logs):
        """Test that most visited pages are returned sorted by count."""
        result = parse_log_file(sample_logs)
        assert "TOP_PAGES" in result
        assert len(result["TOP_PAGES"]) > 0
        # /index.html appears 2 times → should be first
        top_page, top_count = result["TOP_PAGES"][0]
        assert top_page == "/index.html"
        assert top_count == 2

    def test_parse_logs_not_found_count(self, sample_logs):
        """Test that 404 errors are counted correctly."""
        result = parse_log_file(sample_logs)
        assert result["NOT_FOUND_COUNT"] == 2

    def test_parse_logs_top_404_pages(self, sample_logs):
        """Test that pages triggering 404 are tracked."""
        result = parse_log_file(sample_logs)
        assert "TOP_404_PAGES" in result
        assert len(result["TOP_404_PAGES"]) > 0
        page, count = result["TOP_404_PAGES"][0]
        assert page == "/notfound"
        assert count == 2

    def test_parse_logs_most_viewed_page(self, sample_logs):
        """Test that the most viewed page is returned as a dedicated field."""
        result = parse_log_file(sample_logs)
        assert "MOST_VIEWED_PAGE" in result
        page, count = result["MOST_VIEWED_PAGE"]
        assert page == "/index.html"
        assert count == 2

    def test_parse_logs_last_errors(self, sample_logs):
        """Test that the last 5 error logs are returned."""
        result = parse_log_file(sample_logs)
        assert "LAST_ERRORS" in result
        # sample_logs has 2x 404 and 1x 500 → 3 error lines
        assert len(result["LAST_ERRORS"]) == 3
        # Last error line is the 500
        assert "500" in result["LAST_ERRORS"][-1]

    def test_parse_logs_last_errors_capped_at_5(self):
        """Test that LAST_ERRORS never exceeds 5 entries."""
        many_errors = "".join(
            f'10.0.0.{i} - - [01/Jan/2025:10:00:00 +0000] "GET /err HTTP/1.1" 500 0 "-" "-"\n'
            for i in range(10)
        )
        result = parse_log_file(many_errors)
        assert len(result["LAST_ERRORS"]) == 5

    def test_parse_logs_most_viewed_page_empty(self):
        """Test that MOST_VIEWED_PAGE is None when no logs are present."""
        result = parse_log_file("")
        assert result["MOST_VIEWED_PAGE"] is None

    def test_parse_logs_empty(self):
        """Test parsing empty logs."""
        result = parse_log_file("")
        assert result["LINES"] == 0
        assert result["INFO"] == 0
        assert result["WARN"] == 0
        assert result["ERROR"] == 0
        assert result["UNIQUE_IPS"] == 0
        assert result["NOT_FOUND_COUNT"] == 0
        assert result["TOP_IPS"] == []
        assert result["TOP_PAGES"] == []
        assert result["TOP_404_PAGES"] == []

    def test_parse_logs_malformed_lines(self):
        """Test that malformed lines are handled gracefully."""
        logs = (
            '192.168.1.1 - - [01/Jan/2025:10:00:00 +0000] "GET /index.html HTTP/1.1" 200 1234 "-" "Mozilla/5.0"\n'
            "this is not a valid log line\n"
            "another bad line\n"
            '192.168.1.2 - - [01/Jan/2025:10:01:00 +0000] "POST /api HTTP/1.1" 201 567 "-" "Mozilla/5.0"\n'
        )
        result = parse_log_file(logs)
        assert result["LINES"] == 4
        assert result["INFO"] == 2

    def test_parse_logs_various_methods(self):
        """Test parsing logs with various HTTP methods."""
        logs = (
            '192.168.1.1 - - [01/Jan/2025:10:00:00 +0000] "GET /page HTTP/1.1" 200 100 "-" "Mozilla/5.0"\n'
            '192.168.1.1 - - [01/Jan/2025:10:01:00 +0000] "POST /api HTTP/1.1" 201 50 "-" "Mozilla/5.0"\n'
            '192.168.1.1 - - [01/Jan/2025:10:02:00 +0000] "DELETE /resource HTTP/1.1" 204 0 "-" "Mozilla/5.0"\n'
            '192.168.1.1 - - [01/Jan/2025:10:03:00 +0000] "PUT /update HTTP/1.1" 200 100 "-" "Mozilla/5.0"\n'
        )
        result = parse_log_file(logs)
        assert result["LINES"] == 4
        assert result["INFO"] == 4

    def test_parse_logs_status_codes(self):
        """Test that status codes are properly categorized."""
        logs = (
            '192.168.1.1 - - [01/Jan/2025:10:00:00 +0000] "GET / HTTP/1.1" 200 100 "-" "Mozilla/5.0"\n'
            '192.168.1.1 - - [01/Jan/2025:10:01:00 +0000] "GET / HTTP/1.1" 301 0 "-" "Mozilla/5.0"\n'
            '192.168.1.1 - - [01/Jan/2025:10:02:00 +0000] "GET / HTTP/1.1" 400 50 "-" "Mozilla/5.0"\n'
            '192.168.1.1 - - [01/Jan/2025:10:03:00 +0000] "GET / HTTP/1.1" 403 50 "-" "Mozilla/5.0"\n'
            '192.168.1.1 - - [01/Jan/2025:10:04:00 +0000] "GET / HTTP/1.1" 502 0 "-" "Mozilla/5.0"\n'
        )
        result = parse_log_file(logs)
        assert result["INFO"] == 2   # 200, 301
        assert result["WARN"] == 2   # 400, 403
        assert result["ERROR"] == 1  # 502
        assert result["NOT_FOUND_COUNT"] == 0
