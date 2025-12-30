import os
from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from app.routers import autenticacion  

app = FastAPI()

# 1. Montar carpetas de recursos directamente desde la raíz
# Esto permite que el navegador encuentre /css/estilo.css o /imagenes/logo.png
app.mount("/css", StaticFiles(directory="css"), name="css")
app.mount("/imagenes", StaticFiles(directory="imagenes"), name="imagenes")

#Para los HTMLs como archivos estáticos además de plantillas:
app.mount("/html", StaticFiles(directory="html"), name="html")

# Configuracion de Jinja2 para usar la carpeta 'html'
templates = Jinja2Templates(directory="html")

# Rutas de lógica
app.include_router(autenticacion.router)

# 4. Ruta principal (Index)
@app.get("/", response_class=HTMLResponse)
async def read_index(request: Request):
    # Busca 'Index.html' dentro de la carpeta 'html' configurada arriba
    return templates.TemplateResponse("Index.html", {"request": request})

# Ruta opcional para facilitar el acceso a otras páginas 
@app.get("/{pagina}.html", response_class=HTMLResponse)
async def servir_paginas(request: Request, pagina: str):
    return templates.TemplateResponse(f"{pagina}.html", {"request": request})