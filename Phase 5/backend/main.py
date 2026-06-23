from fastapi import FastAPI, Request, Form
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse, JSONResponse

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
    get_total_branches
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
            "warehouses": get_all_warehouses(),
            "total_warehouses": get_total_warehouses()
        }
    )

@app.get("/inventory")
def inventory(request: Request):
    return templates.TemplateResponse(
        request,
        "inventory/list.html",
        {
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
        request,
        "branches/list.html",
        {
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
        request,
        "cities/list.html",
        {
            "city": get_all_cities(),
            "total_cities": get_total_cities()
        }
    )

@app.get("/employees")
def employees(request: Request):
    return templates.TemplateResponse(
        request,
        "employees/list.html",
        {
            "employee": get_all_employees(),
            "total_employees": get_total_employees()
        }
    )

@app.get("/shipping-companies")
def shipping_companies(request: Request):
    return templates.TemplateResponse(
        request,
        "shipping_companies/list.html",
        {
            "shipping_companies":  get_all_shipping_companies(),
            "total_shipping_companies": get_total_shipping_companies()
        }
    )

@app.get("/branch-warehouse")
def branch_warehouse(request: Request):
    return templates.TemplateResponse(
        request,
        "branch_warehouse/list.html",
        {
            "branch_warehouse": get_all_branch_warehouse(),
            "total_branch_warehouse": get_total_branch_warehouse()
        }
    )

@app.get("/product-suppliers")
def product_suppliers(request: Request):
    return templates.TemplateResponse(
        request,
        "product_suppliers/list.html",
        {
            "product_suppliers": get_all_product_suppliers(),
            "total_product_suppliers": get_total_product_suppliers()
        }
    )
@app.get("/supplies")
def supplies(request: Request):
    return templates.TemplateResponse(
        request,
        "supplies/list.html",
        {
            "supplies": get_all_supplies(),
            "total_supplies": get_total_supplies()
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