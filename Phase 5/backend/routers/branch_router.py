from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse, JSONResponse
from fastapi.templating import Jinja2Templates

from services.branch_service import (
    get_all_branches,
    get_total_branches,
    create_branch,
    update_branch,
    delete_branch,
    get_branch_by_id
)

templates = Jinja2Templates(directory="../templates")

router = APIRouter()


@router.get("/branches")
def branches(
    request: Request,
    message: str = None,
    message_type: str = None
):
    return templates.TemplateResponse(
        "branches/list.html",
        {
            "request": request,
            "branch": get_all_branches(),
            "total_branches": get_total_branches(),
            "message": message,
            "message_type": message_type
        }
    )


@router.post("/branches/add")
def add_branch_route(
    branch_name: str = Form(...),
    branch_address: str = Form(None),
    phone: str = Form(None),
    city_id: str = Form(None),
    work_id: str = Form(None),
    opening_date: str = Form(None)
):

    try:

        create_branch(
            branch_name=branch_name,
            branch_address=branch_address or None,
            phone=phone or None,
            city_id=int(city_id) if city_id else None,
            work_id=int(work_id) if work_id else None,
            opening_date=opening_date or None
        )

        return RedirectResponse(
            url="/branches?message=Branch added successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/branches?message={str(e)}&message_type=error",
            status_code=303
        )


@router.get("/branches/{branch_id}")
def get_branch(branch_id: int):

    branch = get_branch_by_id(branch_id)

    if not branch:
        return JSONResponse(
            status_code=404,
            content={"error": "Branch not found"}
        )

    return branch


@router.post("/branches/update")
def update_branch_route(
    branch_id: int = Form(...),
    branch_name: str = Form(None),
    branch_address: str = Form(None),
    phone: str = Form(None),
    city_id: str = Form(None),
    work_id: str = Form(None),
    opening_date: str = Form(None)
):

    try:

        update_branch(
            branch_id=branch_id,
            branch_name=branch_name or None,
            branch_address=branch_address or None,
            phone=phone or None,
            city_id=int(city_id) if city_id else None,
            work_id=int(work_id) if work_id else None,
            opening_date=opening_date or None
        )

        return RedirectResponse(
            url="/branches?message=Branch updated successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/branches?message={str(e)}&message_type=error",
            status_code=303
        )


@router.post("/branches/delete")
def delete_branch_route(
    branch_id: int = Form(...)
):

    try:

        delete_branch(branch_id)

        return RedirectResponse(
            url="/branches?message=Branch deleted successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/branches?message={str(e)}&message_type=error",
            status_code=303
        )