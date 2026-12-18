from fastapi import FastAPI
from app.database import engine, Base
from app import models
from app.routes import invoice_routes
from app.routes import invoice_routes, document_routes

app = FastAPI(
    title="AI Invoice Management System",
    description="AI-powered invoice processing application",
    version="1.0.0"
)

Base.metadata.create_all(bind=engine)

app.include_router(invoice_routes.router)
app.include_router(document_routes.router)

@app.get("/")
def home():
    return {
        "message": "Welcome to AI Invoice Management System"
}