import os
from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers import expenses, users, auth, budgets

app = FastAPI()

FRONTEND_URL = os.getenv("FRONTEND_URL", "").rstrip("/")

allowed_origins = ["http://localhost:5173"]

if FRONTEND_URL:
    allowed_origins.append(FRONTEND_URL)

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Expense Tracker API is running"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

app.include_router(auth.router)
app.include_router(expenses.router)
app.include_router(users.router)
app.include_router(budgets.router)