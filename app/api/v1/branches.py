"""Branch-related API endpoints."""
from fastapi import APIRouter, HTTPException

from app.models.schemas import Branch
from app.services.data_service import data_service

router = APIRouter()


@router.get("/branches/{ifsc}", response_model=Branch)
async def get_branch_by_ifsc(ifsc: str):
    """Get branch details by IFSC code.

    Args:
        ifsc: IFSC code of the branch (case-insensitive).

    Returns:
        Complete branch details including bank information.

    Raises:
        HTTPException: 404 if branch is not found.
    """
    try:
        branch = data_service.get_branch_by_ifsc(ifsc)
        if branch is None:
            raise HTTPException(
                status_code=404,
                detail=f"Branch with IFSC {ifsc} not found"
            )
        return branch
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))
