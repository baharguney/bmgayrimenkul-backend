from dotenv import load_dotenv
load_dotenv()

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware



from routes.admin_routes import router as admin_router
from routes.property_routes import router as property_router
from routes.contact_routes import router as contact_router



app = FastAPI(title="Real Estate API")

# =====================
# CORS
# =====================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# =====================
# ROUTERS
# =====================
app.include_router(admin_router)
app.include_router(property_router)
app.include_router(contact_router)

# =====================
# ROOT TEST
# =====================
@app.get("/")
def root():
    return {"message": "API çalışıyor 🚀"}
