from pydantic import BaseModel


class GetWordPressErrorCountResponseSchema(BaseModel):
    """Response schema for error count."""

    error_count: int
    warning_count: int


class GetWordPressErrorsResponseSchema(BaseModel):
    """Response schema for recent errors."""

    errors: list[dict]
    count: int


class GetWordPressPagesResponseSchema(BaseModel):
    """Response schema for most viewed pages."""

    pages: list[dict]
    count: int
