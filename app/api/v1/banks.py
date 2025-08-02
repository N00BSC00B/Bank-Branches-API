"""Bank-related API endpoints."""
from typing import List
from fastapi import APIRouter, HTTPException

from app.models.schemas import Bank
from app.services.data_service import data_service

router = APIRouter()


@router.get("/banks/", response_model=List[Bank])
async def get_all_banks():
    """Get all unique banks.

    Returns:
        List of all unique banks with their IDs and names.
    """
    try:
        banks = data_service.get_all_banks()
        return banks
    except RuntimeError as e:
        raise HTTPException(status_code=500, detail=str(e))
