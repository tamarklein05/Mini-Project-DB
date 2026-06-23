from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates
from services.dashboard_service import get_shipment_status_distribution

from services.dashboard_service import get_dashboard_stats

router = APIRouter()

templates = Jinja2Templates(directory="../templates")


# =====================================================
# DASHBOARD ROUTE
# =====================================================

@router.get("/")
def dashboard(request: Request):

    stats = get_dashboard_stats()
    status_distribution = get_shipment_status_distribution()

    return templates.TemplateResponse(
        "dashboard.html",
        {
            "request": request,
            "stats": stats,
            "status_distribution": status_distribution
        }
    )