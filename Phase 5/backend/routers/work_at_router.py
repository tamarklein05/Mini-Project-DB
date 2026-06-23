from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse, JSONResponse
from fastapi.templating import Jinja2Templates

from services.work_at_service import (
    get_all_works,
    get_total_works,
    get_work_by_id,
    create_work,
    update_work,
    delete_work
)

templates = Jinja2Templates(directory="../templates")

router = APIRouter()


# =====================================
# PAGE
# =====================================

@router.get("/work-at")
def works(
    request: Request,
    message: str = None,
    message_type: str = None
):
    return templates.TemplateResponse(
        "work_at/list.html",
        {
            "request": request,
            "work_records": get_all_works(),
            "total_work_records": get_total_works(),
            "message": message,
            "message_type": message_type
        }
    )


# =====================================
# GET WORK
# =====================================

@router.get("/work-at/{work_id}")
def get_work_route(work_id: int):

    work = get_work_by_id(work_id)

    if not work:

        return JSONResponse(
            status_code=404,
            content={
                "error": "Work record not found"
            }
        )

    return work


# =====================================
# ADD
# =====================================

@router.post("/work-at/add")
def add_work(

    work_phone: float = Form(None),
    work_status: str = Form(None),
    work_email: str = Form(None),
    city_id: int = Form(None)

):

    try:

        create_work(
            work_phone=work_phone,
            work_status=work_status,
            work_email=work_email,
            city_id=city_id
        )

        return RedirectResponse(
            url="/work-at?message=Work record added successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/work-at?message={str(e)}&message_type=error",
            status_code=303
        )


# =====================================
# UPDATE
# =====================================

@router.post("/work-at/update")
def update_work_route(

    work_id: int = Form(...),

    work_phone: float = Form(None),
    work_status: str = Form(None),
    work_email: str = Form(None),
    city_id: int = Form(None)

):

    try:

        update_work(
            work_id=work_id,
            work_phone=work_phone,
            work_status=work_status,
            work_email=work_email,
            city_id=city_id
        )

        return RedirectResponse(
            url="/work-at?message=Work record updated successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/work-at?message={str(e)}&message_type=error",
            status_code=303
        )


# =====================================
# DELETE
# =====================================

@router.post("/work-at/delete")
def delete_work_route(
    work_id: int = Form(...)
):

    try:

        delete_work(work_id)

        return RedirectResponse(
            url="/work-at?message=Work record deleted successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/work-at?message={str(e)}&message_type=error",
            status_code=303
        )
