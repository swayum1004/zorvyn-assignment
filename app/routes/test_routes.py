from fastapi import APIRouter, Depends
from app.utils.dependencies import get_current_user, require_roles

router = APIRouter(prefix="/test", tags=["Test"])

@router.get("/me")
def get_me(user = Depends(get_current_user)):
    return user


@router.get("/admin-only")
def admin_only(user = Depends(require_roles("admin"))):
    return {"message": "Welcome Admin!"}


@router.get("/analyst")
def analyst_route(user = Depends(require_roles("admin", "analyst"))):
    return {"message": "Analyst or Admin access"}