
import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from opportunity_routes import router as opportunity_router
from student_routes import router as student_router
from eligibility_routes import router as eligibility_router
from application_routes import router as application_router
from ai_guidance_routes import router as ai_guidance_router
from collection_routes import router as collection_router
from source_registry_routes import router as source_registry_router
from recommendation_routes import router as recommendation_router

from init_database import initialize_database


initialize_database()


app = FastAPI(
    title="AI Life-Admin Navigator",
    description="Student Opportunity Intelligence Platform",
    version="0.5.0",
)


app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        os.getenv("FRONTEND_URL", ""),
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def root():
    return {
        "message": "AI Life-Admin Navigator API is running",
        "version": "0.5.0",
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "AI Life-Admin Navigator API",
    }


app.include_router(opportunity_router)
app.include_router(student_router)
app.include_router(eligibility_router)
app.include_router(application_router)
app.include_router(ai_guidance_router)
app.include_router(collection_router)
app.include_router(source_registry_router)
app.include_router(recommendation_router)
