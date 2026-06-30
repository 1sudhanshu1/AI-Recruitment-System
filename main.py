from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from backend.api.routes import router

app = FastAPI(title="AI Recruitment System")

# Serve CSS
app.mount("/static", StaticFiles(directory="static"), name="static")

# HTML Templates
templates = Jinja2Templates(directory="templates")

# API Routes
app.include_router(router)