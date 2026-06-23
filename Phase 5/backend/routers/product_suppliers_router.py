from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse, JSONResponse
from fastapi.templating import Jinja2Templates

from services.product_suppliers_service import (
    get_all_product_suppliers,
    get_total_product_suppliers,
    get_product_supplier,
    create_product_supplier,
    update_product_supplier,
    delete_product_supplier
)

templates = Jinja2Templates(directory="../templates")

router = APIRouter()


# =====================================
# PAGE
# =====================================

@router.get("/product-suppliers")
def product_suppliers(
    request: Request,
    message: str = None,
    message_type: str = None
):
    return templates.TemplateResponse(
        "product_suppliers/list.html",
        {
            "request": request,
            "product_suppliers": get_all_product_suppliers(),
            "total_product_suppliers": get_total_product_suppliers(),
            "message": message,
            "message_type": message_type
        }
    )


# =====================================
# GET RELATION
# =====================================

@router.get(
    "/product-suppliers/{product_id}/{supplier_id}"
)
def get_relation(
    product_id: int,
    supplier_id: int
):

    relation = get_product_supplier(
        product_id,
        supplier_id
    )

    if not relation:

        return JSONResponse(
            status_code=404,
            content={
                "error": "Relation not found"
            }
        )

    return relation


# =====================================
# ADD
# =====================================

@router.post("/product-suppliers/add")
def add_relation(

    product_id: int = Form(...),
    supplier_id: int = Form(...),

    supplier_price: int = Form(None),
    lead_time: float = Form(None),
    minimum_order_qty: float = Form(None)

):

    try:

        create_product_supplier(
            product_id=product_id,
            supplier_id=supplier_id,
            supplier_price=supplier_price,
            lead_time=lead_time,
            minimum_order_qty=minimum_order_qty
        )

        return RedirectResponse(
            url="/product-suppliers?message=Relation added successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/product-suppliers?message={str(e)}&message_type=error",
            status_code=303
        )


# =====================================
# UPDATE
# =====================================

@router.post("/product-suppliers/update")
def update_relation(

    product_id: int = Form(...),
    supplier_id: int = Form(...),

    supplier_price: int = Form(None),
    lead_time: float = Form(None),
    minimum_order_qty: float = Form(None)

):

    try:

        update_product_supplier(
            product_id=product_id,
            supplier_id=supplier_id,
            supplier_price=supplier_price,
            lead_time=lead_time,
            minimum_order_qty=minimum_order_qty
        )

        return RedirectResponse(
            url="/product-suppliers?message=Relation updated successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/product-suppliers?message={str(e)}&message_type=error",
            status_code=303
        )


# =====================================
# DELETE
# =====================================

@router.post("/product-suppliers/delete")
def delete_relation(

    product_id: int = Form(...),
    supplier_id: int = Form(...)

):

    try:

        delete_product_supplier(
            product_id,
            supplier_id
        )

        return RedirectResponse(
            url="/product-suppliers?message=Relation deleted successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/product-suppliers?message={str(e)}&message_type=error",
            status_code=303
        )