from fastapi import APIRouter , HTTPException , status
import uuid
from app.schemas import issueCreate , issueUpdate , getIssue , IssuesStatus
from app.storage import save_data , load_data

router = APIRouter(prefix= "/api/issues" , tags=["issues"])
# these tags are just for Documentation purpose 


@router.get('/' , response_model=list[getIssue]) # at each route we will assign schema models which we have created in schemas.py
async def get_issues():
    """Retrieve all the issue from the Json File"""
    issues = load_data();
    return issues

@router.post('/' , response_model=getIssue , status_code=status.HTTP_201_CREATED)
async def create_issue(payload : issueCreate):
    issues = load_data()
    issue = {
        "id" : str(uuid.uuid4()),
        "title" : payload.title, 
        "description" : payload.description,
        "priority" : payload.priority,
        "status" : IssuesStatus.open
    }
    issues.append(issue)
    save_data(issues)
    return issue