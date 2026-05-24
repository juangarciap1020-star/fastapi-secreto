from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
import os

app = FastAPI()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
templates = Jinja2Templates(directory=os.path.join(BASE_DIR, "templates"))

USERS = {
    "admin": {"password": "admin123", "name": "Administrador"},
    "carlos": {"password": "pass456", "name": "Carlos Rodríguez"},
    "maria": {"password": "pass789", "name": "María González"},
}

@app.get("/", response_class=HTMLResponse)
async def login_page(request: Request):
    return templates.TemplateResponse(request, "login.html", {"error": None})

@app.post("/login", response_class=HTMLResponse)
async def login(request: Request, username: str = Form(...), password: str = Form(...)):
    user = USERS.get(username)
    if user and user["password"] == password:
        return templates.TemplateResponse(request, "welcome.html", {"name": user["name"], "username": username})
    return templates.TemplateResponse(request, "login.html", {"error": "Usuario o contraseña incorrectos"})

@app.get("/logout", response_class=HTMLResponse)
async def logout(request: Request):
    return templates.TemplateResponse(request, "login.html", {"error": None})