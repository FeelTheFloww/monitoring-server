import os
import re
from collections import Counter


class WordPressLogsService:
    """Service for parsing and analyzing WordPress logs."""

    WORDPRESS_LOG_PATH = "/var/www/wordpress/wp-content/debug.log"

    def __init__(self):
        """Initialize the service."""
        self.log_path = os.environ.get(
            "WORDPRESS_LOG_PATH", self.WORDPRESS_LOG_PATH
        )

    def _read_log_file(self) -> list[str]:
        """Read the WordPress log file."""
        try:
            if not os.path.exists(self.log_path):
                return []
            with open(self.log_path, "r", encoding="utf-8", errors="ignore") as f:
                return f.readlines()
        except Exception:
            return []

    def get_error_count(self) -> dict:
        """Count errors and warnings in logs."""
        lines = self._read_log_file()
        error_count = 0
        warning_count = 0

        for line in lines:
            if " ERROR " in line or "[ERROR]" in line:
                error_count += 1
            elif " WARNING " in line or "[WARNING]" in line:
                warning_count += 1

        return {"error_count": error_count, "warning_count": warning_count}

    def get_recent_errors(self, limit: int = 5) -> list[dict]:
        """Get the most recent error logs."""
        lines = self._read_log_file()
        errors = []

        for line in reversed(lines):
            if " ERROR " in line or "[ERROR]" in line:
                parsed = self._parse_log_line(line)
                if parsed:
                    errors.append(parsed)
                    if len(errors) >= limit:
                        break

        return errors

    def get_most_viewed_pages(self, limit: int = 10) -> list[dict]:
        """Extract most viewed pages from logs."""
        lines = self._read_log_file()
        pages = Counter()

        # Simple regex to find page requests (looks for .php files or paths)
        pattern = r"/([\w\-./]*\.php|[\w\-./]*)"
        
        for line in lines:
            matches = re.findall(pattern, line)
            for match in matches:
                if match and not match.startswith("."):
                    pages[match] += 1

        # Return top pages
        top_pages = [
            {"page": page, "views": count}
            for page, count in pages.most_common(limit)
        ]
        return top_pages

    def _parse_log_line(self, line: str) -> dict | None:
        """Parse a single log line."""
        try:
            # Extract timestamp (assume format like [01-Jan-2026 10:30:45 UTC])
            timestamp_match = re.search(r"\[(.*?)\]", line)
            timestamp = timestamp_match.group(1) if timestamp_match else "unknown"

            # Extract level
            level = "ERROR"
            if " WARNING " in line:
                level = "WARNING"
            elif " NOTICE " in line:
                level = "NOTICE"

            # Get the message (everything after the last bracket)
            message = line.strip()
            if "]" in message:
                message = message[message.rfind("]") + 1 :].strip()

            return {"timestamp": timestamp, "level": level, "message": message[:200]}
        except Exception:
            return None
