from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI(title="Logistics Management System")

app.mount(
    "/static",
    StaticFiles(directory="../static"),
    name="static"
)

templates = Jinja2Templates(directory="../templates")


@app.get("/")
def dashboard(request: Request):

    stats = {
        "products": "-",
        "suppliers": "-",
        "warehouses": "-",
        "shipments": "-",
        "employees": "-",
        "shipping_companies": "-"
    }

    return templates.TemplateResponse(request, "dashboard.html", {"key": "value"})

@app.get("/products")
def products(request: Request):

    return templates.TemplateResponse(
        "products/list.html",
        {
            "request": request,
            "products": [],
            "total_products": "-"
        }
    )

@app.get("/suppliers")
def suppliers(request: Request):

    return templates.TemplateResponse(
        "suppliers/list.html",
        {
            "request": request,
            "suppliers": [],
            "total_suppliers": "-"
        }
    )

@app.get("/warehouses")
def warehouses(request: Request):

    return templates.TemplateResponse(
        "warehouses/list.html",
        {
            "request": request,
            "warehouses": [],
            "total_warehouses": "-"
        }
    )

@app.get("/inventory")
def inventory(request: Request):

    return templates.TemplateResponse(
        "inventory/list.html",
        {
            "request": request,
            "inventory": [],
            "total_inventory": "-"
        }
    )