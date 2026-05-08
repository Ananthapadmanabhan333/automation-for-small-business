from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from core.config import settings

# Modular routers
from inventory.router import router as inventory_router
from crm.router import router as crm_router
from billing.router import router as billing_router

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="Plug-and-play APIs for Inventory, CRM, and Billing.",
)

# Set up CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins
    allow_credentials=True,
    allow_methods=["*"],  # Allows all methods
    allow_headers=["*"],  # Allows all headers
)

# Include Routers (Modular architecture)
app.include_router(inventory_router, prefix=f"{settings.API_V1_STR}/inventory", tags=["Inventory"])
app.include_router(crm_router, prefix=f"{settings.API_V1_STR}/crm", tags=["CRM"])
app.include_router(billing_router, prefix=f"{settings.API_V1_STR}/billing", tags=["Billing"])

@app.get("/")
def read_root():
    return {"message": "Welcome to SaaS Automation Engine. Go to /docs for API documentation."}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
