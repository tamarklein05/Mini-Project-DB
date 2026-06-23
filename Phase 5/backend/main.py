from fastapi import FastAPI, Request, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

# -----------------------------
# SERVICES
# -----------------------------
from services.product_service import (
    get_all_products,
    get_total_products
)

from services.supplier_service import (
    get_all_suppliers,
    get_total_suppliers
)

from services.branch_service import (
    get_all_branches,
    get_total_branches,
    add_branch,
    update_branch,
    delete_branch,
    get_branch_by_id
)

from services.branch_warehouse_service import (
    get_all_branch_warehouse,
    get_total_branch_warehouse,
)

from services.city_service import (
    get_all_cities,
    get_total_cities,
)

from services.employee_service import (
    get_all_employees,
    get_total_employees,
)

from services.inventory_service import (
    get_all_inventories,
    get_total_inventories,
)

from services.product_suppliers_service import (
    get_all_product_suppliers,
    get_total_product_suppliers,
)

from services.shipping_company_service import (
    get_all_shipping_companies,
    get_total_shipping_companies,
)

from services.supplies_service import (
    get_all_supplies,
    get_total_supplies,
)

from services.warehouse_service import (
    get_all_warehouses,
    get_total_warehouses,
)

from services.shipments_service import (
    get_all_shipments,
    get_total_shipments,
)

from services.trasportsfrom_service import (
    get_all_transports,
    get_total_transports,
)

from services.work_at_service import (
    get_all_works,
    get_total_works,
)

# -----------------------------
# APP SETUP
# -----------------------------
app = FastAPI(title="Logistics Management System")

app.mount(
    "/static",
    StaticFiles(directory="../static"),
    name="static"
)

templates = Jinja2Templates(directory="../templates")


# =============================
# DASHBOARD
# =============================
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
    return templates.TemplateResponse(
        "dashboard.html",
        {"request": request, "stats": stats}
    )


# =============================
# HTML PAGES (READ ONLY)
# =============================

@app.get("/products")
def products(request: Request):
    return templates.TemplateResponse(
        "products/list.html",
        {
            "request": request,
            "products": get_all_products(),
            "total_products": get_total_products()
        }
    )


@app.get("/suppliers")
def suppliers(request: Request):
    return templates.TemplateResponse(
        "suppliers/list.html",
        {
            "request": request,
            "suppliers": get_all_suppliers(),
            "total_suppliers": get_total_suppliers()
        }
    )


@app.get("/warehouses")
def warehouses(request: Request):
    return templates.TemplateResponse(
        "warehouses/list.html",
        {
            "request": request,
            "warehouses": get_all_warehouses(),
            "total_warehouses": get_total_warehouses()
        }
    )


@app.get("/inventory")
def inventory(request: Request):
    return templates.TemplateResponse(
        "inventory/list.html",
        {
            "request": request,
            "inventory": get_all_inventories(),
            "total_inventory": get_total_inventories()
        }
    )


@app.get("/branches")
def branches(request: Request):
    return templates.TemplateResponse(
        "branches/list.html",
        {
            "request": request,
            "branch": get_all_branches(),
            "total_branches": get_total_branches()
        }
    )


@app.get("/cities")
def cities(request: Request):
    return templates.TemplateResponse(
        "cities/list.html",
        {
            "request": request,
            "city": get_all_cities(),
            "total_cities": get_total_cities()
        }
    )


@app.get("/shipments")
def shipments(request: Request):
    return templates.TemplateResponse(
        "shipments/list.html",
        {
            "request": request,
            "shipments": get_all_shipments(),
            "total_shipments": get_total_shipments()
        }
    )


@app.get("/employees")
def employees(request: Request):
    return templates.TemplateResponse(
        "employees/list.html",
        {
            "request": request,
            "employee": get_all_employees(),
            "total_employees": get_total_employees()
        }
    )


@app.get("/shipping-companies")
def shipping_companies(request: Request):
    return templates.TemplateResponse(
        "shipping_companies/list.html",
        {
            "request": request,
            "shipping_companies": get_all_shipping_companies(),
            "total_shipping_companies": get_total_shipping_companies()
        }
    )


@app.get("/branch-warehouse")
def branch_warehouse(request: Request):
    return templates.TemplateResponse(
        "branch_warehouse/list.html",
        {
            "request": request,
            "branch_warehouse": get_all_branch_warehouse(),
            "total_branch_warehouse": get_total_branch_warehouse()
        }
    )


@app.get("/product-suppliers")
def product_suppliers(request: Request):
    return templates.TemplateResponse(
        "product_suppliers/list.html",
        {
            "request": request,
            "product_suppliers": get_all_product_suppliers(),
            "total_product_suppliers": get_total_product_suppliers()
        }
    )


@app.get("/supplies")
def supplies(request: Request):
    return templates.TemplateResponse(
        "supplies/list.html",
        {
            "request": request,
            "supplies": get_all_supplies(),
            "total_supplies": get_total_supplies()
        }
    )


@app.get("/transportsfrom")
def transportsfrom(request: Request):
    return templates.TemplateResponse(
        "transportsfrom/list.html",
        {
            "request": request,
            "transports": get_all_transports(),
            "total_transports": get_total_transports()
        }
    )


@app.get("/work-at")
def work_at(request: Request):
    return templates.TemplateResponse(
        "work_at/list.html",
        {
            "request": request,
            "work_records": get_all_works(),
            "total_work_records": get_total_works()
        }
    )


# =============================
# BRANCH CRUD API
# =============================

@app.post("/branches/api")
async def create_branch_api(request: Request):
    try:
        data = await request.json()
        add_branch(data)
        return {"message": "Branch created successfully"}

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.put("/branches/api/{branch_id}")
async def update_branch_api(branch_id: int, request: Request):
    try:
        data = await request.json()
        update_branch(branch_id, data)
        return {"message": "Branch updated successfully"}

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))


@app.delete("/branches/api/{branch_id}")
async def delete_branch_api(branch_id: int):
    try:
        delete_branch(branch_id)
        return {"message": "Branch deleted successfully"}

    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))