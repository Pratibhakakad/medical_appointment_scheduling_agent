from fastapi import FastAPI
from backend.api import calendly_integration as calendly_router   # relative import
import uvicorn
import os

app = FastAPI(title="Mock Calendly Integration - Appointment Scheduling Agent")

app.include_router(calendly_router.router)

@app.get("/")
def root():
    return {"message": "Appointment Scheduling Agent (Mock Calendly) - see /docs for API"}

if __name__ == "__main__":
    port = int(os.getenv("BACKEND_PORT", "8000"))
    uvicorn.run("backend.main:app", host="0.0.0.0", port=port, reload=True)
