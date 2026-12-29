from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers.ppe_detector import router as ppe_router

app = FastAPI(title="Industrial Safety AI Pipeline")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(ppe_router)

@app.get("/")
def root():
    return {"status": "Active", "module": "PPE Safety Auditor Backend"}