from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse, JSONResponse
from fastapi.templating import Jinja2Templates

from services.inventory_service import (
    get_all_inventories,
    get_total_inventories,
    get_inventory_by_id,
    create_inventory,
    update_inventory,
    delete_inventory
)

templates = Jinja2Templates(directory="../templates")

router = APIRouter()


# =====================================
# PAGE
# =====================================

@router.get("/inventory")
def inventory(
    request: Request,
    message: str = None,
    message_type: str = None
):
    return templates.TemplateResponse(
        "inventory/list.html",
        {
            "request": request,
            "inventory": get_all_inventories(),
            "total_inventory": get_total_inventories(),
            "message": message,
            "message_type": message_type
        }
    )


# =====================================
# GET INVENTORY
# =====================================

@router.get("/inventory/{inventory_id}")
def get_inventory(inventory_id: int):

    inventory = get_inventory_by_id(inventory_id)

    if not inventory:
        return JSONResponse(
            status_code=404,
            content={"error": "Inventory not found"}
        )

    return inventory


# =====================================
# ADD INVENTORY
# =====================================

@router.post("/inventory/add")
def add_inventory_route(

    quantity: float = Form(...),
    shelf_location: str = Form(None),
    status: str = Form(None),
    min_quantity: int = Form(None),
    warehouse_id: int = Form(None),
    product_id: int = Form(None),
    last_update: str = Form(None)

):

    try:

        create_inventory(
            quantity=quantity,
            shelf_location=shelf_location or None,
            status=status or None,
            min_quantity=min_quantity,
            warehouse_id=warehouse_id,
            product_id=product_id,
            last_update=last_update or None
        )

        return RedirectResponse(
            url="/inventory?message=Inventory record added successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/inventory?message={str(e)}&message_type=error",
            status_code=303
        )


# =====================================
# UPDATE INVENTORY
# =====================================

@router.post("/inventory/update")
def update_inventory_route(

    inventory_id: int = Form(...),

    quantity: float = Form(None),
    shelf_location: str = Form(None),
    status: str = Form(None),
    min_quantity: int = Form(None),
    warehouse_id: int = Form(None),
    product_id: int = Form(None),
    last_update: str = Form(None)

):

    try:

        update_inventory(
            inventory_id=inventory_id,
            quantity=quantity,
            shelf_location=shelf_location or None,
            status=status or None,
            min_quantity=min_quantity,
            warehouse_id=warehouse_id,
            product_id=product_id,
            last_update=last_update or None
        )

        return RedirectResponse(
            url="/inventory?message=Inventory record updated successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/inventory?message={str(e)}&message_type=error",
            status_code=303
        )


# =====================================
# DELETE INVENTORY
# =====================================

@router.post("/inventory/delete")
def delete_inventory_route(
    inventory_id: int = Form(...)
):

    try:

        delete_inventory(inventory_id)

        return RedirectResponse(
            url="/inventory?message=Inventory record deleted successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/inventory?message={str(e)}&message_type=error",
            status_code=303
        )