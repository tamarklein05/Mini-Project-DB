from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse, JSONResponse
from fastapi.templating import Jinja2Templates

from services.branch_warehouse_service import (
    get_all_branch_warehouse,
    get_total_branch_warehouse,
    get_branch_warehouse_by_id,
    create_branch_warehouse,
    update_branch_warehouse,
    delete_branch_warehouse
)

templates = Jinja2Templates(directory="../templates")

router = APIRouter()


# =====================================
# PAGE
# =====================================

@router.get("/branch-warehouse")
def branch_warehouse(
    request: Request,
    message: str = None,
    message_type: str = None
):
    return templates.TemplateResponse(
        "branch_warehouse/list.html",
        {
            "request": request,
            "branch_warehouse": get_all_branch_warehouse(),
            "total_branch_warehouse": get_total_branch_warehouse(),
            "message": message,
            "message_type": message_type
        }
    )


# =====================================
# GET RELATION
# =====================================

@router.get(
    "/branch-warehouse/{branch_id}/{warehouse_id}"
)
def get_relation(
    branch_id: int,
    warehouse_id: int
):

    relation = get_branch_warehouse_by_id(
        branch_id,
        warehouse_id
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

@router.post("/branch-warehouse/add")
def add_relation(

    branch_id: int = Form(...),
    warehouse_id: int = Form(...),
    delivery_days: int = Form(None),
    is_primary: bool = Form(None)

):

    try:

        create_branch_warehouse(
            branch_id=branch_id,
            warehouse_id=warehouse_id,
            delivery_days=delivery_days,
            is_primary=is_primary
        )

        return RedirectResponse(
            url="/branch-warehouse?message=Relation added successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/branch-warehouse?message={str(e)}&message_type=error",
            status_code=303
        )


# =====================================
# UPDATE
# =====================================

@router.post("/branch-warehouse/update")
def update_relation(

    branch_id: int = Form(...),
    warehouse_id: int = Form(...),
    delivery_days: int = Form(None),
    is_primary: bool = Form(None)

):

    try:

        update_branch_warehouse(
            branch_id=branch_id,
            warehouse_id=warehouse_id,
            delivery_days=delivery_days,
            is_primary=is_primary
        )

        return RedirectResponse(
            url="/branch-warehouse?message=Relation updated successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/branch-warehouse?message={str(e)}&message_type=error",
            status_code=303
        )


# =====================================
# DELETE
# =====================================

@router.post("/branch-warehouse/delete")
def delete_relation(

    branch_id: int = Form(...),
    warehouse_id: int = Form(...)

):

    try:

        delete_branch_warehouse(
            branch_id,
            warehouse_id
        )

        return RedirectResponse(
            url="/branch-warehouse?message=Relation deleted successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/branch-warehouse?message={str(e)}&message_type=error",
            status_code=303
        )