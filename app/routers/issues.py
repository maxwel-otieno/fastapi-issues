from fastapi import APIRouter, HTTPException, status
from app.models import IssueCreate, IssueUpdate, IssueOut
from app.storage import load_data, save_data
import uuid

router = APIRouter(prefix="/api/v1/issues", tags=["issues"])

@router.get("/", response_model=list[IssueOut], status_code=status.HTTP_200_OK)
def get_issues():
    """Get all issues"""
    issues = load_data()
    return issues

@router.post("/", response_model=IssueOut, status_code=status.HTTP_201_CREATED)
def create_issue(payload: IssueCreate):
    """Create a new issue"""
    try:
        issues = load_data()
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))

    # If the data is found and loaded, create a new issue
    new_issue = {
        "id": str(uuid.uuid4()),
        "title": payload.title,
        "description": payload.description,
        "priority": payload.priority,
        "status": payload.status
    }
    issues.append(new_issue)
    save_data(issues)
    return new_issue

@router.get("/{issue_id}", response_model=IssueOut, status_code=status.HTTP_200_OK)
def get_issue(issue_id: str):
    """Get a single issue by id"""
    issues = load_data()
    for issue in issues:
        if issue["id"] == issue_id:
            return issue

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Issue with id '{issue_id}' not found")

@router.put("/{issue_id}", response_model=IssueOut, status_code=status.HTTP_200_OK)
def update_issue(issue_id: str, payload: IssueUpdate):
    """Update an issue by id"""
    issues = load_data()
    for index, issue in enumerate(issues):
        if issue["id"] == issue_id:
            if payload.title is not None:
                issue["title"] = payload.title
            if payload.description is not None:
                issue["description"] = payload.description
            if payload.priority is not None:
                issue["priority"] = payload.priority
            if payload.status is not None:
                issue["status"] = payload.status

            issues[index] = issue
            save_data(issues)
            return issue

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Issue with id '{issue_id}' not found")

@router.delete("/{issue_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_issue(issue_id: str):
    issues = load_data()
    for index, issue in enumerate(issues):
        if issue["id"] == issue_id:
            issues.pop(index)
            save_data(issues)
            return
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Issue with id '{issue_id}' not found")