from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routers import cart

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Cart Service", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
app.include_router(cart.router, prefix="/api/cart", tags=["Cart"])

@app.get("/")
async def root():
    return {"service": "Cart Service", "port": 8003}

@app.get("/health")
async def health():
    return {"status": "healthy"}