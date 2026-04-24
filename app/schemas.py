from enum import Enum
from pydantic import BaseModel , Field
from typing import Optional

class IssuesStatus(str , Enum) :
    open = "open"
    in_progress = "in_progress"
    closed = "closed"

class IssuePriority(str , Enum): # this bracket values allow you to make this class a Enum by inheritance of Enum 
    low = "low"
    medium = "medium"
    high = "high"

class issueCreate(BaseModel):
    title : str = Field(min_length=3 , max_length=50)
    description:str = Field(min_length=5 , max_length=1000)
    priority : IssuePriority = IssuePriority.medium 


class issueUpdate(BaseModel):
    title: Optional[str] = Field(default=None , max_length=100)
    description : Optional[str] = Field(default=None , max_length=1000)
    priority : Optional[IssuePriority] = None
    status : Optional[IssuesStatus] = None

class getIssue(BaseModel) :
    id : str
    title : str
    description : str
    priority : IssuePriority
    status : IssuesStatus
