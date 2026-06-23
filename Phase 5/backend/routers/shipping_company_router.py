from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse, JSONResponse
from fastapi.templating import Jinja2Templates

from services.shipping_company_service import (
    get_all_shipping_companies,
    get_total_shipping_companies,
    get_shipping_company_by_id,
    create_shipping_company,
    update_shipping_company,
    delete_shipping_company
)

templates = Jinja2Templates(directory="../templates")

router = APIRouter()


# =====================================
# PAGE
# =====================================

@router.get("/shipping-companies")
def shipping_companies(
    request: Request,
    message: str = None,
    message_type: str = None
):
    return templates.TemplateResponse(
        "shipping_companies/list.html",
        {
            "request": request,
            "shipping_companies": get_all_shipping_companies(),
            "total_shipping_companies": get_total_shipping_companies(),
            "message": message,
            "message_type": message_type
        }
    )


# =====================================
# GET COMPANY
# =====================================

@router.get("/shipping-companies/{shipping_company_id}")
def get_company(shipping_company_id: int):

    company = get_shipping_company_by_id(
        shipping_company_id
    )

    if not company:

        return JSONResponse(
            status_code=404,
            content={
                "error": "Shipping company not found"
            }
        )

    return company


# =====================================
# ADD
# =====================================

@router.post("/shipping-companies/add")
def add_company(

    shipping_company_name: str = Form(None),
    contact_phone: float = Form(None),
    email: str = Form(None),
    service_regions: str = Form(None),
    contract_number: float = Form(None),
    vehicle_type: str = Form(None),
    status: str = Form(None)

):

    try:

        create_shipping_company(
            shipping_company_name=shipping_company_name,
            contact_phone=contact_phone,
            email=email,
            service_regions=service_regions,
            contract_number=contract_number,
            vehicle_type=vehicle_type,
            status=status
        )

        return RedirectResponse(
            url="/shipping-companies?message=Shipping company added successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/shipping-companies?message={str(e)}&message_type=error",
            status_code=303
        )


# =====================================
# UPDATE
# =====================================

@router.post("/shipping-companies/update")
def update_company(

    shipping_company_id: int = Form(...),

    shipping_company_name: str = Form(None),
    contact_phone: float = Form(None),
    email: str = Form(None),
    service_regions: str = Form(None),
    contract_number: float = Form(None),
    vehicle_type: str = Form(None),
    status: str = Form(None)

):

    try:

        update_shipping_company(
            shipping_company_id=shipping_company_id,
            shipping_company_name=shipping_company_name,
            contact_phone=contact_phone,
            email=email,
            service_regions=service_regions,
            contract_number=contract_number,
            vehicle_type=vehicle_type,
            status=status
        )

        return RedirectResponse(
            url="/shipping-companies?message=Shipping company updated successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/shipping-companies?message={str(e)}&message_type=error",
            status_code=303
        )


# =====================================
# DELETE
# =====================================

@router.post("/shipping-companies/delete")
def delete_company(
    shipping_company_id: int = Form(...)
):

    try:

        delete_shipping_company(
            shipping_company_id
        )

        return RedirectResponse(
            url="/shipping-companies?message=Shipping company deleted successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/shipping-companies?message={str(e)}&message_type=error",
            status_code=303
        )