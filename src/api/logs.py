"""
This module defines API routes for handling log parsing.
"""
import os
import re

from fastapi import APIRouter
from pydantic import BaseModel

from scripts.log_parser import parse_log_file

logs_router = APIRouter(prefix="/logs", tags=["logs"])


class LogFileRequest(BaseModel):
    """Request model for log file parsing."""
    file_path: str


_DEFAULT_LOG_PATH = "/var/log/apache2/access.log"
_LAST_ERRORS_LIMIT = 5
_STATUS_RE = re.compile(r'" (\d{3}) ')


@logs_router.post("/parse")
async def parse_logs(request: LogFileRequest):
    """
    Parse a log file from a file path and return statistics.

    Args:
        request (LogFileRequest): Contains the file_path to the log file.

    Returns:
        dict: Parsed log statistics.
    Raises:
        FileNotFoundError: If the file does not exist.
    """
    with open(request.file_path, "r", encoding="utf-8", errors="replace") as f:
        content = f.read()
    return parse_log_file(content)


@logs_router.get("/wordpress/stats")
async def wordpress_stats():
    """
    Return Apache access log statistics for the WordPress site.

    Reads the log file configured via the APACHE_LOG_PATH environment variable
    (defaults to /var/log/apache2/access.log) and returns parsed metrics
    including unique IPs, top pages, error counts, and the most recent errors.

    Returns:
        dict: Parsed log statistics with an additional LAST_ERRORS list.
    """
    log_path = os.environ.get("APACHE_LOG_PATH", _DEFAULT_LOG_PATH)

    if not os.path.exists(log_path):
        return {
            "UNIQUE_IPS": 0,
            "INFO": 0,
            "WARN": 0,
            "ERROR": 0,
            "TOP_IPS": [],
            "TOP_PAGES": [],
            "TOP_404_PAGES": [],
            "NOT_FOUND_COUNT": 0,
            "LINES": 0,
            "LAST_ERRORS": [],
        }

    with open(log_path, "r", encoding="utf-8", errors="replace") as f:
        content = f.read()

    stats = parse_log_file(content)

    last_errors = []
    for line in reversed(content.splitlines()):
        line = line.strip()
        if not line:
            continue
        m = _STATUS_RE.search(line)
        if m and int(m.group(1)) >= 400:
            last_errors.append(line[:200])
            if len(last_errors) >= _LAST_ERRORS_LIMIT:
                break

    stats["LAST_ERRORS"] = last_errors
    return stats
