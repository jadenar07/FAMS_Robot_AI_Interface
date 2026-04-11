# modelsPydantic.py
from pydantic import BaseModel
from typing import List, Dict, Optional, Any

class QueryRequest(BaseModel):
    org_id: int
    session_id: int
    query: str

class QueryResponse(BaseModel):
    answer: str

class Message(BaseModel):
    session_id: int
    session_name: str
    message_id: int
    author: str
    user_id: int
    content: str
    timestamp: str

class UpdateChatHistory(BaseModel):
    all_messages: Dict[int, List[Message]]

class UpdateOrgInfo(BaseModel):
    org_id: int
    org_name: str
    org_purpose: Optional[str] = "null"
    number_of_channels: int
    number_of_members: int

class UpdateSessionInfo(BaseModel):
    session_id: int
    org_id: int
    session_name: str
    session_purpose: Optional[str] = "null"
    number_of_messages: int
    number_of_members: int
    last_message_timestamp: Optional[str] = "null"
    first_message_timestamp: Optional[str] = "null"

class UpdateMemberInfo(BaseModel):
    user_id: int
    session_id: int
    session_list_id: str
    user_name: str
    user_description: Optional[str] = "null"
    message_sent: int

class UpdateSessionList(BaseModel):
    user_id: int
    user_name: str
    org_id: int
    session_ids: List[int]

class CollectionCreate(BaseModel):
    name: str
    description: Optional[str] = None
    metadata: Optional[Dict[str, Any]] = {}
    