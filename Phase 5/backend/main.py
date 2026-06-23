from fastapi import FastAPI, Request, Form
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse, JSONResponse

from routers.branch_router import router as branch_router
from routers.branch_warehouse_router import router as branch_warehouse_router
from routers.city_router import router as city_router
from routers.employee_router import router as employee_router
from routers.inventory_router import router as inventory_router
from routers.dashboard_router import router as dashboard_router
from routers.product_router import router as product_router
from routers.product_suppliers_router import (
    router as product_suppliers_router
)
from routers.shipping_company_router import (
    router as shipping_company_router
)
from routers.supplier_router import (
    router as supplier_router
)
from routers.supplies_router import (
    router as supplies_router
)
from routers.transportsfrom_router import (
    router as transports_router
)
from routers.warehouse_router import (
    router as warehouse_router
)
from routers.work_at_router import (
    router as work_at_router
)
from routers.shipment_router import (
    router as shipment_router
)
from routers.analytics_router import router as analytics_router

app = FastAPI(title="Logistics Management System")

app.include_router(branch_router)
app.include_router(branch_warehouse_router)
app.include_router(city_router)
app.include_router(employee_router)
app.include_router(inventory_router)
app.include_router(product_router)
app.include_router(product_suppliers_router)
app.include_router(shipping_company_router)
app.include_router(supplier_router)
app.include_router(supplies_router)
app.include_router(transports_router)
app.include_router(warehouse_router)
app.include_router(work_at_router)
app.include_router(shipment_router)
app.include_router(dashboard_router)
app.include_router(analytics_router)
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
    return templates.TemplateResponse(
        "dashboard.html",
        {"request": request, "stats": stats}
    )