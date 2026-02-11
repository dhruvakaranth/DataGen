from typing import Any, Dict, Optional
from pydantic import BaseModel, Field


class APISuccessResponse(BaseModel):
    """
    Docstring for APISuccessResponse
    """
    data:dict[str,Any] = Field(..., description="The main content of the successful API response.")
    message:Optional[str] = Field(..., description="A message indicating the success of the API operation.")
    status:int = Field(..., description="HTTP status code representing the success of the API operation.")

class APIErrorResponse(BaseModel):
    """
    Docstring for APIErrorResponse
    """
    data:dict[str,Any] = Field(..., description="The main content of the error API response.")
    message:Optional[str] = Field(..., description="A message indicating the error of the API operation.")
    status:int = Field(..., description="HTTP status code representing the error of the API operation.")

