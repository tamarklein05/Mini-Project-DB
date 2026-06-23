from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

from services.analytics_service import (
    get_shipments_by_status,
    get_shipments_by_company,
    get_top_category_per_region,
    get_employee_hiring_stats
)

router = APIRouter()

templates = Jinja2Templates(directory="../templates")


@router.get("/analytics")
def analytics(request: Request, status: str = None, company_id: int = None):

    status_shipments = []
    company_shipments = []

    # אם חיפשת לפי סטטוס
    if status:
        try:
            status_shipments = get_shipments_by_status(status)
        except Exception as e:
            print("STATUS ERROR:", e)

    # אם חיפשת לפי חברה
    if company_id:
        try:
            company_shipments = get_shipments_by_company(company_id)
        except Exception as e:
            print("COMPANY ERROR:", e)

    return templates.TemplateResponse(
        "analytics.html",   # ✔ חשוב: לא analytics/list.html
        {
            "request": request,
            "top_categories": get_top_category_per_region(),
            "hiring_stats": get_employee_hiring_stats(),
            "status_shipments": status_shipments,
            "company_shipments": company_shipments
        }
    )