"""
This module defines API routes for handling log parsing.
"""
from fastapi import APIRouter, File, UploadFile

from scripts.log_parser import parse_log_file

logs_router = APIRouter(prefix="/logs", tags=["logs"])


@logs_router.post("/parse")
async def parse_logs(file: UploadFile = File(...)):
    """
    Parse an uploaded log file and return statistics.

    Args:
        file (UploadFile): The log file to parse.

    Returns:
        dict: Parsed log statistics.
    """
    content = await file.read()
    text = content.decode("utf-8", errors="replace")
    return parse_log_file(text)
