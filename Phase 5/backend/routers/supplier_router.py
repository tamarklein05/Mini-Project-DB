from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse, JSONResponse
from fastapi.templating import Jinja2Templates

from services.supplier_service import (
    get_all_suppliers,
    get_total_suppliers,
    get_supplier_by_id,
    create_supplier,
    update_supplier,
    delete_supplier
)

templates = Jinja2Templates(directory="../templates")

router = APIRouter()


# =====================================
# PAGE
# =====================================

@router.get("/suppliers")
def suppliers(
    request: Request,
    message: str = None,
    message_type: str = None
):
    return templates.TemplateResponse(
        "suppliers/list.html",
        {
            "request": request,
            "suppliers": get_all_suppliers(),
            "total_suppliers": get_total_suppliers(),
            "message": message,
            "message_type": message_type
        }
    )


# =====================================
# GET SUPPLIER
# =====================================

@router.get("/suppliers/{supplier_id}")
def get_supplier(
    supplier_id: int
):

    supplier = get_supplier_by_id(
        supplier_id
    )

    if not supplier:

        return JSONResponse(
            status_code=404,
            content={
                "error": "Supplier not found"
            }
        )

    return supplier


# =====================================
# ADD
# =====================================

@router.post("/suppliers/add")
def add_supplier(

    company_name: str = Form(None),
    contact_person: str = Form(None),
    phone: float = Form(None),
    email: str = Form(None),
    supplier_address: str = Form(None),
    tax_id: float = Form(None),
    payment_terms: str = Form(None),
    website: str = Form(None),
    status: str = Form(None),
    city_id: int = Form(None)

):

    try:

        create_supplier(
            company_name=company_name,
            contact_person=contact_person,
            phone=phone,
            email=email,
            supplier_address=supplier_address,
            tax_id=tax_id,
            payment_terms=payment_terms,
            website=website,
            status=status,
            city_id=city_id
        )

        return RedirectResponse(
            url="/suppliers?message=Supplier added successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/suppliers?message={str(e)}&message_type=error",
            status_code=303
        )


# =====================================
# UPDATE
# =====================================

@router.post("/suppliers/update")
def update_supplier_route(

    supplier_id: int = Form(...),

    company_name: str = Form(None),
    contact_person: str = Form(None),
    phone: float = Form(None),
    email: str = Form(None),
    supplier_address: str = Form(None),
    tax_id: float = Form(None),
    payment_terms: str = Form(None),
    website: str = Form(None),
    status: str = Form(None),
    city_id: int = Form(None)

):

    try:

        update_supplier(
            supplier_id=supplier_id,
            company_name=company_name,
            contact_person=contact_person,
            phone=phone,
            email=email,
            supplier_address=supplier_address,
            tax_id=tax_id,
            payment_terms=payment_terms,
            website=website,
            status=status,
            city_id=city_id
        )

        return RedirectResponse(
            url="/suppliers?message=Supplier updated successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/suppliers?message={str(e)}&message_type=error",
            status_code=303
        )


# =====================================
# DELETE
# =====================================

@router.post("/suppliers/delete")
def delete_supplier_route(
    supplier_id: int = Form(...)
):

    try:

        delete_supplier(
            supplier_id
        )

        return RedirectResponse(
            url="/suppliers?message=Supplier deleted successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/suppliers?message={str(e)}&message_type=error",
            status_code=303
        )