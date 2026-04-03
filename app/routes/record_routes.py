from fastapi import APIRouter, Depends, Query
from typing import Optional
from datetime import datetime

from app.schemas.record_schema import RecordCreate, RecordUpdate
from app.services.record_service import (
    create_record, get_records, update_record, delete_record
)
from app.utils.dependencies import get_current_user, require_roles

router = APIRouter(prefix="/records", tags=["Records"])


# CREATE (Admin only)
@router.post("/")
def add_record(
    data: RecordCreate,
    user = Depends(require_roles("admin"))
):
    return create_record(data, user)


# GET (All users)
@router.get("/")
def fetch_records(
    type: Optional[str] = None,
    category: Optional[str] = None,
    start_date: Optional[datetime] = None,
    end_date: Optional[datetime] = None,
    user = Depends(get_current_user)
):
    filters = {
        "type": type,
        "category": category,
        "start_date": start_date,
        "end_date": end_date
    }

    return get_records(user, filters)


# UPDATE (Admin only)
@router.put("/{record_id}")
def edit_record(
    record_id: str,
    data: RecordUpdate,
    user = Depends(require_roles("admin"))
):
    return update_record(record_id, data, user)


# DELETE (Admin only)
@router.delete("/{record_id}")
def remove_record(
    record_id: str,
    user = Depends(require_roles("admin"))
):
    return delete_record(record_id, user)