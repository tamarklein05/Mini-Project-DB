from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from services.product_service import (
    get_all_products,
    get_total_products
)

from services.supplier_service import (
    get_all_suppliers,
    get_total_suppliers
)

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
    return templates.TemplateResponse(request, "dashboard.html", {"stats": stats})

@app.get("/products")
def products(request: Request):
    return templates.TemplateResponse(
        request,
        "products/list.html",
        {
            "products": get_all_products(),
            "total_products": get_total_products()
        }
    )

@app.get("/suppliers")
def suppliers(request: Request):
    return templates.TemplateResponse(
        request,
        "suppliers/list.html",
        {
            "suppliers": get_all_suppliers(),
            "total_suppliers": get_total_suppliers()
        }
    )

@app.get("/warehouses")
def warehouses(request: Request):
    return templates.TemplateResponse(
        request,
        "warehouses/list.html",
        {
            "warehouses": [],
            "total_warehouses": "-"
        }
    )

@app.get("/inventory")
def inventory(request: Request):
    return templates.TemplateResponse(
        request,
        "inventory/list.html",
        {
            "inventory": [],
            "total_inventory": "-"
        }
    )

@app.get("/branches")
def branches(request: Request):
    return templates.TemplateResponse(
        request,
        "branches/list.html",
        {
            "branch": [],
            "total_branches": "-"
        }
    )

@app.get("/cities")
def cities(request: Request):
    return templates.TemplateResponse(
        request,
        "cities/list.html",
        {
            "city": [],
            "total_cities": "-"
        }
    )

@app.get("/employees")
def employees(request: Request):
    return templates.TemplateResponse(
        request,
        "employees/list.html",
        {
            "employee": [],
            "total_employees": "-"
        }
    )

@app.get("/shipping-companies")
def shipping_companies(request: Request):
    return templates.TemplateResponse(
        request,
        "shipping_companies/list.html",
        {
            "shipping_companies": [],
            "total_shipping_companies": "-"
        }
    )

@app.get("/branch-warehouse")
def branch_warehouse(request: Request):
    return templates.TemplateResponse(
        request,
        "branch_warehouse/list.html",
        {
            "branch_warehouse": [],
            "total_branch_warehouse": "-"
        }
    )

@app.get("/product-suppliers")
def product_suppliers(request: Request):
    return templates.TemplateResponse(
        request,
        "product_suppliers/list.html",
        {
            "product_suppliers": [],
            "total_product_suppliers": "-"
        }
    )
@app.get("/supplies")
def supplies(request: Request):
    return templates.TemplateResponse(
        request,
        "supplies/list.html",
        {
            "supplies": [],
            "total_supplies": "-"
        }
    )
@app.get("/transportsfrom")
def transportsfrom(request: Request):
    return templates.TemplateResponse(
        request,
        "transportsfrom/list.html",
        {
            "transports": [],
            "total_transports": "-"
        }
    )

@app.get("/work-at")
def work_at(request: Request):
    return templates.TemplateResponse(
        request,
        "work_at/list.html",
        {
            "work_records": [],
            "total_work_records": "-"
        }
    )