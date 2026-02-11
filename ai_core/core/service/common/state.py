from typing import Annotated

from langgraph.graph.message import add_messages
from typing_extensions import TypedDict
from typing import Optional
from pydantic import BaseModel, Field

class State(TypedDict):
    messages: Annotated[list, add_messages]
    threadId: str
    query:Optional[str]

class SqlQueryOutput(BaseModel):
    query: str = Field(..., description="Executable SQL query")