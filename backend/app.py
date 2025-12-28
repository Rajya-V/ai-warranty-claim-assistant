from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.auth import router as auth_router
from api.chat import router as chat_router
from api.warranty import router as warranty_router
from api.claims import router as claims_router
from api.admin import router as admin_router
from db.init_db import init_db

from api.claims import router as claims_router



app = FastAPI(title="AI Warranty Claim Assistant")
init_db()  # 🔥 ensures tables exist

# ✅ CORS MUST COME BEFORE ROUTES
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:3000",
        "http://127.0.0.1:3000",
    ],
    allow_credentials=True,
    allow_methods=["*"],   # allows OPTIONS
    allow_headers=["*"],   # allows Content-Type, Authorization
)

# ✅ API ROUTES (AFTER CORS)
app.include_router(chat_router, prefix="/api")
app.include_router(warranty_router, prefix="/api")
app.include_router(claims_router, prefix="/api")
app.include_router(auth_router, prefix="/api")
app.include_router(admin_router, prefix="/api")

app.include_router(claims_router)

# ✅ HEALTH CHECK
@app.get("/")
def health():
    return {"status": "Backend running"}
