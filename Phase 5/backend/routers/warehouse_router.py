from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse, JSONResponse
from fastapi.templating import Jinja2Templates

from services.warehouse_service import (
    get_all_warehouses,
    get_total_warehouses,
    get_warehouse_by_id,
    create_warehouse,
    update_warehouse,
    delete_warehouse
)

templates = Jinja2Templates(directory="../templates")

router = APIRouter()


# =====================================
# PAGE
# =====================================

@router.get("/warehouses")
def warehouses(
    request: Request,
    message: str = None,
    message_type: str = None
):
    return templates.TemplateResponse(
        "warehouses/list.html",
        {
            "request": request,
            "warehouses": get_all_warehouses(),
            "total_warehouses": get_total_warehouses(),
            "message": message,
            "message_type": message_type
        }
    )


# =====================================
# GET WAREHOUSE
# =====================================

@router.get("/warehouses/{warehouse_id}")
def get_warehouse_route(
    warehouse_id: int
):

    warehouse = get_warehouse_by_id(
        warehouse_id
    )

    if not warehouse:

        return JSONResponse(
            status_code=404,
            content={
                "error": "Warehouse not found"
            }
        )

    return warehouse


# =====================================
# ADD
# =====================================

@router.post("/warehouses/add")
def add_warehouse(

    warehouse_name: str = Form(None),
    capacity: float = Form(None),
    employee_id: int = Form(None),
    city_id: int = Form(None),
    work_id: int = Form(None)

):

    try:

        create_warehouse(
            warehouse_name=warehouse_name,
            capacity=capacity,
            employee_id=employee_id,
            city_id=city_id,
            work_id=work_id
        )

        return RedirectResponse(
            url="/warehouses?message=Warehouse added successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/warehouses?message={str(e)}&message_type=error",
            status_code=303
        )


# =====================================
# UPDATE
# =====================================

@router.post("/warehouses/update")
def update_warehouse_route(

    warehouse_id: int = Form(...),

    warehouse_name: str = Form(None),
    capacity: float = Form(None),
    employee_id: int = Form(None),
    city_id: int = Form(None),
    work_id: int = Form(None)

):

    try:

        update_warehouse(
            warehouse_id=warehouse_id,
            warehouse_name=warehouse_name,
            capacity=capacity,
            employee_id=employee_id,
            city_id=city_id,
            work_id=work_id
        )

        return RedirectResponse(
            url="/warehouses?message=Warehouse updated successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/warehouses?message={str(e)}&message_type=error",
            status_code=303
        )


# =====================================
# DELETE
# =====================================

@router.post("/warehouses/delete")
def delete_warehouse_route(
    warehouse_id: int = Form(...)
):

    try:

        delete_warehouse(
            warehouse_id
        )

        return RedirectResponse(
            url="/warehouses?message=Warehouse deleted successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/warehouses?message={str(e)}&message_type=error",
            status_code=303
        )