from fastapi import APIRouter, Depends
from app.utils.dependencies import get_current_user, require_roles
from app.services.dashboard_service import (
    get_summary,
    get_category_breakdown,
    get_monthly_trends
)

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])


# Summary
@router.get("/summary")
def summary(user = Depends(get_current_user)):
    return get_summary(user)


# Category
@router.get("/categories")
def category_breakdown(user = Depends(get_current_user)):
    return get_category_breakdown(user)


# Monthly trends
@router.get("/trends")
def trends(user = Depends(get_current_user)):
    return get_monthly_trends(user)