from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse, JSONResponse
from fastapi.templating import Jinja2Templates

from services.supplies_service import (
    get_all_supplies,
    get_total_supplies,
    get_supply,
    create_supply,
    update_supply,
    delete_supply
)

templates = Jinja2Templates(directory="../templates")

router = APIRouter()


# =====================================
# PAGE
# =====================================

@router.get("/supplies")
def supplies(
    request: Request,
    message: str = None,
    message_type: str = None
):
    return templates.TemplateResponse(
        "supplies/list.html",
        {
            "request": request,
            "supplies": get_all_supplies(),
            "total_supplies": get_total_supplies(),
            "message": message,
            "message_type": message_type
        }
    )


# =====================================
# GET SUPPLY
# =====================================

@router.get(
    "/supplies/{supplier_id}/{inventory_id}/{delivery_time}"
)
def get_supply_route(
    supplier_id: int,
    inventory_id: int,
    delivery_time: str
):

    supply = get_supply(
        supplier_id,
        inventory_id,
        delivery_time
    )

    if not supply:

        return JSONResponse(
            status_code=404,
            content={
                "error": "Supply not found"
            }
        )

    return supply


# =====================================
# ADD
# =====================================

@router.post("/supplies/add")
def add_supply_route(

    supplier_id: int = Form(...),
    inventory_id: int = Form(...),
    delivery_time: str = Form(...)

):

    try:

        create_supply(
            supplier_id=supplier_id,
            inventory_id=inventory_id,
            delivery_time=delivery_time
        )

        return RedirectResponse(
            url="/supplies?message=Supply added successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/supplies?message={str(e)}&message_type=error",
            status_code=303
        )


# =====================================
# UPDATE
# =====================================

@router.post("/supplies/update")
def update_supply_route(

    supplier_id: int = Form(...),
    inventory_id: int = Form(...),

    old_delivery_time: str = Form(...),
    new_delivery_time: str = Form(...)

):

    try:

        update_supply(
            supplier_id=supplier_id,
            inventory_id=inventory_id,
            old_delivery_time=old_delivery_time,
            new_delivery_time=new_delivery_time
        )

        return RedirectResponse(
            url="/supplies?message=Supply updated successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/supplies?message={str(e)}&message_type=error",
            status_code=303
        )


# =====================================
# DELETE
# =====================================

@router.post("/supplies/delete")
def delete_supply_route(

    supplier_id: int = Form(...),
    inventory_id: int = Form(...),
    delivery_time: str = Form(...)

):

    try:

        delete_supply(
            supplier_id,
            inventory_id,
            delivery_time
        )

        return RedirectResponse(
            url="/supplies?message=Supply deleted successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/supplies?message={str(e)}&message_type=error",
            status_code=303
        )