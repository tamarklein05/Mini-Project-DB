from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse, JSONResponse
from fastapi.templating import Jinja2Templates

from services.city_service import (
    get_all_cities,
    get_total_cities,
    get_city_by_id,
    create_city,
    update_city,
    delete_city
)

templates = Jinja2Templates(directory="../templates")

router = APIRouter()


# =====================================
# PAGE
# =====================================

@router.get("/cities")
def cities(
    request: Request,
    message: str = None,
    message_type: str = None
):
    return templates.TemplateResponse(
        "cities/list.html",
        {
            "request": request,
            "city": get_all_cities(),
            "total_cities": get_total_cities(),
            "message": message,
            "message_type": message_type
        }
    )


# =====================================
# GET CITY
# =====================================

@router.get("/cities/{city_id}")
def get_city(city_id: int):

    city = get_city_by_id(city_id)

    if not city:
        return JSONResponse(
            status_code=404,
            content={"error": "City not found"}
        )

    return city


# =====================================
# ADD CITY
# =====================================

@router.post("/cities/add")
def add_city_route(

    city_name: str = Form(...),
    zipcode: str = Form(None),
    region: str = Form(None),
    country: str = Form(None)

):

    try:

        create_city(
            city_name=city_name,
            zipcode=zipcode or None,
            region=region or None,
            country=country or None
        )

        return RedirectResponse(
            url="/cities?message=City added successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/cities?message={str(e)}&message_type=error",
            status_code=303
        )


# =====================================
# UPDATE CITY
# =====================================

@router.post("/cities/update")
def update_city_route(

    city_id: int = Form(...),
    city_name: str = Form(None),
    zipcode: str = Form(None),
    region: str = Form(None),
    country: str = Form(None)

):

    try:

        update_city(
            city_id=city_id,
            city_name=city_name or None,
            zipcode=zipcode or None,
            region=region or None,
            country=country or None
        )

        return RedirectResponse(
            url="/cities?message=City updated successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/cities?message={str(e)}&message_type=error",
            status_code=303
        )


# =====================================
# DELETE CITY
# =====================================

@router.post("/cities/delete")
def delete_city_route(

    city_id: int = Form(...)

):

    try:

        delete_city(city_id)

        return RedirectResponse(
            url="/cities?message=City deleted successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/cities?message={str(e)}&message_type=error",
            status_code=303
        )