from pydantic import BaseModel


# RAM data model
class Ram(BaseModel):
    """
    Pydantic data model for representing RAM information.
    Attributes:
        usage (str): The RAM usage in string format.
    """
    usage: str
