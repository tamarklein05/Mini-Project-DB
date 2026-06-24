from fastapi import APIRouter, Request
from fastapi.encoders import jsonable_encoder
from fastapi.responses import JSONResponse
from fastapi.templating import Jinja2Templates

from services.analytics_service import (
    get_shipments_by_status,
    get_shipments_by_company,
    get_top_category_per_region,
    get_employee_hiring_stats,
    update_shipment_status_procedure
)

router = APIRouter()

templates = Jinja2Templates(directory="../templates")


@router.get("/analytics")
def analytics(request: Request):

    return templates.TemplateResponse(
        "analytics.html",
        {
            "request": request,
            "top_categories": get_top_category_per_region(),
            "hiring_stats": get_employee_hiring_stats()
        }
    )


@router.get("/analytics/status")
def analytics_status(status: str):

    data = get_shipments_by_status(status)

    return JSONResponse(
        content=jsonable_encoder(data)
    )


@router.get("/analytics/company")
def analytics_company(company_id: int):

    data = get_shipments_by_company(company_id)

    return JSONResponse(
        content=jsonable_encoder(data)
    )

@router.post("/analytics/update-status")
def update_status(data: dict):

    result = update_shipment_status_procedure(
        data["shipment_id"],
        data["new_status"],
        data.get("note")
    )

    return JSONResponse(
    content=jsonable_encoder(result)
)