from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routers import products

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Product Service",
    description="Quản lý sản phẩm và thực đơn",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(products.router, prefix="/api/products", tags=["Products"])

@app.get("/")
async def root():
    return {"service": "Product Service", "version": "1.0.0", "port": 8002}

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "product-service"}