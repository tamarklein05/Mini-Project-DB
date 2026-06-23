from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse, JSONResponse
from fastapi.templating import Jinja2Templates

from services.transportsfrom_service import (
    get_all_transports,
    get_total_transports,
    get_transport,
    create_transport,
    update_transport,
    delete_transport
)

templates = Jinja2Templates(directory="../templates")

router = APIRouter()


# =====================================
# PAGE
# =====================================

@router.get("/transportsfrom")
def transports(
    request: Request,
    message: str = None,
    message_type: str = None
):
    return templates.TemplateResponse(
        "transportsfrom/list.html",
        {
            "request": request,
            "transports": get_all_transports(),
            "total_transports": get_total_transports(),
            "message": message,
            "message_type": message_type
        }
    )


# =====================================
# GET TRANSPORT
# =====================================

@router.get(
    "/transportsfrom/{company_id}/{warehouse_id}"
)
def get_transport_route(
    company_id: int,
    warehouse_id: int
):

    transport = get_transport(
        company_id,
        warehouse_id
    )

    if not transport:

        return JSONResponse(
            status_code=404,
            content={
                "error": "Transport relation not found"
            }
        )

    return transport


# =====================================
# ADD
# =====================================

@router.post("/transportsfrom/add")
def add_transport(

    company_id: int = Form(...),
    warehouse_id: int = Form(...)

):

    try:

        create_transport(
            company_id,
            warehouse_id
        )

        return RedirectResponse(
            url="/transportsfrom?message=Relation added successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/transportsfrom?message={str(e)}&message_type=error",
            status_code=303
        )


# =====================================
# UPDATE
# =====================================

@router.post("/transportsfrom/update")
def update_transport_route(

    old_company_id: int = Form(...),
    old_warehouse_id: int = Form(...),

    new_company_id: int = Form(...),
    new_warehouse_id: int = Form(...)

):

    try:

        update_transport(
            old_company_id,
            old_warehouse_id,
            new_company_id,
            new_warehouse_id
        )

        return RedirectResponse(
            url="/transportsfrom?message=Relation updated successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/transportsfrom?message={str(e)}&message_type=error",
            status_code=303
        )


# =====================================
# DELETE
# =====================================

@router.post("/transportsfrom/delete")
def delete_transport_route(

    company_id: int = Form(...),
    warehouse_id: int = Form(...)

):

    try:

        delete_transport(
            company_id,
            warehouse_id
        )

        return RedirectResponse(
            url="/transportsfrom?message=Relation deleted successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/transportsfrom?message={str(e)}&message_type=error",
            status_code=303
        )