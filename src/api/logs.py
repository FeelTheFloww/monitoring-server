"""
This module defines API routes for handling log parsing.
"""
from pydantic import BaseModel
from fastapi import APIRouter

from scripts.log_parser import parse_log_file

logs_router = APIRouter(prefix="/logs", tags=["logs"])


class LogFileRequest(BaseModel):
    """Request model for log file parsing."""
    file_path: str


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
    with open(request.file_path, 'r', encoding='utf-8', errors='replace') as f:
        content = f.read()
    return parse_log_file(content)
