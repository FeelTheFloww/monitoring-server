from pydantic import BaseModel


class WordPressError(BaseModel):
    """WordPress error log entry."""

    timestamp: str
    level: str
    message: str


class WordPressPage(BaseModel):
    """WordPress page view."""

    page: str
    views: int
