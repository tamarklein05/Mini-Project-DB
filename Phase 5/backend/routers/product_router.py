from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse, JSONResponse
from fastapi.templating import Jinja2Templates

from services.product_service import (
    get_all_products,
    get_total_products,
    get_product_by_id,
    create_product,
    update_product,
    delete_product
)

templates = Jinja2Templates(directory="../templates")

router = APIRouter()


# =====================================
# PAGE
# =====================================

@router.get("/products")
def products(
    request: Request,
    message: str = None,
    message_type: str = None
):
    return templates.TemplateResponse(
        "products/list.html",
        {
            "request": request,
            "products": get_all_products(),
            "total_products": get_total_products(),
            "message": message,
            "message_type": message_type
        }
    )


# =====================================
# GET PRODUCT
# =====================================

@router.get("/products/{product_id}")
def get_product(product_id: int):

    product = get_product_by_id(product_id)

    if not product:
        return JSONResponse(
            status_code=404,
            content={"error": "Product not found"}
        )

    return product


# =====================================
# ADD PRODUCT
# =====================================

@router.post("/products/add")
def add_product_route(

    product_name: str = Form(None),
    category: str = Form(None),
    size_range: str = Form(None),
    price: float = Form(...),
    sku: float = Form(None),
    barcode: float = Form(None),
    description: str = Form(None),
    weight: float = Form(None),
    status: str = Form(None),
    category_id: int = Form(None)

):

    try:

        create_product(
            product_name=product_name or None,
            category=category or None,
            size_range=size_range or None,
            price=price,
            sku=sku,
            barcode=barcode,
            description=description or None,
            weight=weight,
            status=status or None,
            category_id=category_id
        )

        return RedirectResponse(
            url="/products?message=Product added successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/products?message={str(e)}&message_type=error",
            status_code=303
        )


# =====================================
# UPDATE PRODUCT
# =====================================

@router.post("/products/update")
def update_product_route(

    product_id: int = Form(...),

    product_name: str = Form(None),
    category: str = Form(None),
    size_range: str = Form(None),
    price: float = Form(None),
    sku: float = Form(None),
    barcode: float = Form(None),
    description: str = Form(None),
    weight: float = Form(None),
    status: str = Form(None),
    category_id: int = Form(None)

):

    try:

        update_product(
            product_id=product_id,
            product_name=product_name or None,
            category=category or None,
            size_range=size_range or None,
            price=price,
            sku=sku,
            barcode=barcode,
            description=description or None,
            weight=weight,
            status=status or None,
            category_id=category_id
        )

        return RedirectResponse(
            url="/products?message=Product updated successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/products?message={str(e)}&message_type=error",
            status_code=303
        )


# =====================================
# DELETE PRODUCT
# =====================================

@router.post("/products/delete")
def delete_product_route(
    product_id: int = Form(...)
):

    try:

        delete_product(product_id)

        return RedirectResponse(
            url="/products?message=Product deleted successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/products?message={str(e)}&message_type=error",
            status_code=303
        )