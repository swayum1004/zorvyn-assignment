from fastapi import FastAPI
from app.config.db import db
from app.routes.auth_routes import router as auth_router
from app.routes.test_routes import router as test_router
from app.routes.record_routes import router as record_router
from app.routes.dashboard_routes import router as dashboard_router

app = FastAPI()

app.include_router(auth_router)
app.include_router(test_router)
app.include_router(record_router)
app.include_router(dashboard_router)

@app.get("/")
def root():
    return {"message": "API is running 🚀"}

@app.get("/test-db")
def test_db():
    collections = db.list_collection_names()
    return {
        "status": "connected",
        "collections": collections
    }