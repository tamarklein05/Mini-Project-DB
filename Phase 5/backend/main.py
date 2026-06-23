from fastapi import FastAPI, Request, Form
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse, JSONResponse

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

from services.branch_service import (
    get_all_branches,
    get_total_branches,
    create_branch,
    update_branch,
    delete_branch,
    get_branch_by_id
)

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
def branches(
    request: Request,
    message: str = None,
    message_type: str = None
):
    return templates.TemplateResponse(
        "branches/list.html",
        {
            "request": request,
            "branch": get_all_branches(),
            "total_branches": get_total_branches(),
            "message": message,
            "message_type": message_type
        }
    )

@app.post("/branches/add")
def add_branch(
    branch_name: str = Form(...),
    branch_address: str = Form(None),
    phone: str = Form(None),
    city_id: str = Form(None),
    work_id: str = Form(None),
    opening_date: str = Form(None)
):

    try:

        create_branch(
            branch_name=branch_name,
            branch_address=branch_address or None,
            phone=phone or None,
            city_id=int(city_id) if city_id else None,
            work_id=int(work_id) if work_id else None,
            opening_date=opening_date or None
        )

        return RedirectResponse(
            url="/branches?message=Branch added successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/branches?message={str(e)}&message_type=error",
            status_code=303
        )

@app.get("/branches/{branch_id}")
def get_branch(branch_id: int):

    branch = get_branch_by_id(branch_id)

    if not branch:
        return JSONResponse(
            status_code=404,
            content={"error": "Branch not found"}
        )

    return branch

@app.post("/branches/update")
def update_branch_route(
    branch_id: int = Form(...),
    branch_name: str = Form(None),
    branch_address: str = Form(None),
    phone: str = Form(None),
    city_id: str = Form(None),
    work_id: str = Form(None),
    opening_date: str = Form(None)
):

    try:

        update_branch(
            branch_id=branch_id,
            branch_name=branch_name or None,
            branch_address=branch_address or None,
            phone=phone or None,
            city_id=int(city_id) if city_id else None,
            work_id=int(work_id) if work_id else None,
            opening_date=opening_date or None
        )

        return RedirectResponse(
            url="/branches?message=Branch updated successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/branches?message={str(e)}&message_type=error",
            status_code=303
        )
    
@app.post("/branches/delete")
def delete_branch_route(
    branch_id: int = Form(...)
):

    try:

        delete_branch(branch_id)

        return RedirectResponse(
            url="/branches?message=Branch deleted successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/branches?message={str(e)}&message_type=error",
            status_code=303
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