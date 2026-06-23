from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse, JSONResponse
from fastapi.templating import Jinja2Templates

from services.shipments_service import (
    get_all_shipments,
    get_total_shipments,
    get_shipment_by_id,
    create_shipment,
    update_shipment,
    delete_shipment
)

templates = Jinja2Templates(directory="../templates")

router = APIRouter()


# =====================================
# PAGE
# =====================================

@router.get("/shipments")
def shipments(
    request: Request,
    message: str = None,
    message_type: str = None
):
    return templates.TemplateResponse(
        "shipments/list.html",
        {
            "request": request,
            "shipments": get_all_shipments(),
            "total_shipments": get_total_shipments(),
            "message": message,
            "message_type": message_type
        }
    )


# =====================================
# GET SHIPMENT
# =====================================

@router.get("/shipments/{shipment_id}")
def get_shipment_route(
    shipment_id: int
):

    shipment = get_shipment_by_id(
        shipment_id
    )

    if not shipment:

        return JSONResponse(
            status_code=404,
            content={
                "error": "Shipment not found"
            }
        )

    return shipment


# =====================================
# ADD
# =====================================

@router.post("/shipments/add")
def add_shipment(

    expected_arrival_date: str = Form(None),
    actual_arrival_date: str = Form(None),
    status: str = Form(None),
    tracking_number: float = Form(None),
    shipping_company_id: int = Form(None),
    product_id: int = Form(None),
    warehouse_id: int = Form(None),
    branch_id: int = Form(None),
    notes: str = Form(None)

):

    try:

        create_shipment(
            expected_arrival_date=expected_arrival_date,
            actual_arrival_date=actual_arrival_date,
            status=status,
            tracking_number=tracking_number,
            shipping_company_id=shipping_company_id,
            product_id=product_id,
            warehouse_id=warehouse_id,
            branch_id=branch_id,
            notes=notes
        )

        return RedirectResponse(
            url="/shipments?message=Shipment added successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/shipments?message={str(e)}&message_type=error",
            status_code=303
        )


# =====================================
# UPDATE
# =====================================

@router.post("/shipments/update")
def update_shipment_route(

    shipment_id: int = Form(...),

    expected_arrival_date: str = Form(None),
    actual_arrival_date: str = Form(None),
    status: str = Form(None),
    tracking_number: float = Form(None),
    shipping_company_id: int = Form(None),
    product_id: int = Form(None),
    warehouse_id: int = Form(None),
    branch_id: int = Form(None),
    notes: str = Form(None)

):

    try:

        update_shipment(
            shipment_id=shipment_id,
            expected_arrival_date=expected_arrival_date,
            actual_arrival_date=actual_arrival_date,
            status=status,
            tracking_number=tracking_number,
            shipping_company_id=shipping_company_id,
            product_id=product_id,
            warehouse_id=warehouse_id,
            branch_id=branch_id,
            notes=notes
        )

        return RedirectResponse(
            url="/shipments?message=Shipment updated successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/shipments?message={str(e)}&message_type=error",
            status_code=303
        )


# =====================================
# DELETE
# =====================================

@router.post("/shipments/delete")
def delete_shipment_route(
    shipment_id: int = Form(...)
):

    try:

        delete_shipment(
            shipment_id
        )

        return RedirectResponse(
            url="/shipments?message=Shipment deleted successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/shipments?message={str(e)}&message_type=error",
            status_code=303
        )