"""Pydantic models for API responses."""
from pydantic import BaseModel


class Bank(BaseModel):
    """Bank model representing a bank entity."""
    id: int
    name: str


class Branch(BaseModel):
    """Branch model representing a complete branch with bank information."""
    ifsc: str
    branch: str
    address: str
    city: str
    district: str
    state: str
    bank: Bank
