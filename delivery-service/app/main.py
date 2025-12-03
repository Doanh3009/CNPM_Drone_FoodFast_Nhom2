from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routers import delivery

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Delivery Service", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
app.include_router(delivery.router, prefix="/api/delivery", tags=["Delivery"])

@app.get("/")
async def root():
    return {"service": "Delivery Service", "port": 8006}

@app.get("/health")
async def health():
    return {"status": "healthy"}