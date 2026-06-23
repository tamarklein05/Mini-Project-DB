from fastapi import APIRouter, Request, Form
from fastapi.responses import RedirectResponse, JSONResponse
from fastapi.templating import Jinja2Templates

from services.employee_service import (
    get_all_employees,
    get_total_employees,
    get_employee_by_id,
    create_employee,
    update_employee,
    delete_employee
)

templates = Jinja2Templates(directory="../templates")

router = APIRouter()


# =====================================
# PAGE
# =====================================

@router.get("/employees")
def employees(
    request: Request,
    message: str = None,
    message_type: str = None
):
    return templates.TemplateResponse(
        "employees/list.html",
        {
            "request": request,
            "employee": get_all_employees(),
            "total_employees": get_total_employees(),
            "message": message,
            "message_type": message_type
        }
    )


# =====================================
# GET EMPLOYEE
# =====================================

@router.get("/employees/{employee_id}")
def get_employee(employee_id: int):

    employee = get_employee_by_id(employee_id)

    if not employee:
        return JSONResponse(
            status_code=404,
            content={"error": "Employee not found"}
        )

    return employee


# =====================================
# ADD EMPLOYEE
# =====================================

@router.post("/employees/add")
def add_employee_route(

    first_name: str = Form(None),
    last_name: str = Form(None),
    phone: str = Form(...),
    email: str = Form(None),
    hire_date: str = Form(None),
    branch_id: str = Form(None),
    city_name: str = Form(None),
    status: str = Form(None),
    salary: str = Form(None),
    hours_work: str = Form(None),
    city_id: str = Form(None),
    work_id: str = Form(None)

):

    try:

        create_employee(
            first_name=first_name or None,
            last_name=last_name or None,
            phone=phone,
            email=email or None,
            hire_date=hire_date or None,
            branch_id=int(branch_id) if branch_id else None,
            city_name=city_name or None,
            status=status or None,
            salary=float(salary) if salary else None,
            hours_work=float(hours_work) if hours_work else None,
            city_id=int(city_id) if city_id else None,
            work_id=int(work_id) if work_id else None
        )

        return RedirectResponse(
            url="/employees?message=Employee added successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/employees?message={str(e)}&message_type=error",
            status_code=303
        )


# =====================================
# UPDATE EMPLOYEE
# =====================================

@router.post("/employees/update")
def update_employee_route(

    employee_id: int = Form(...),

    first_name: str = Form(None),
    last_name: str = Form(None),
    phone: str = Form(None),
    email: str = Form(None),
    hire_date: str = Form(None),
    branch_id: str = Form(None),
    city_name: str = Form(None),
    status: str = Form(None),
    salary: str = Form(None),
    hours_work: str = Form(None),
    city_id: str = Form(None),
    work_id: str = Form(None)

):

    try:

        update_employee(
            employee_id=employee_id,
            first_name=first_name or None,
            last_name=last_name or None,
            phone=phone or None,
            email=email or None,
            hire_date=hire_date or None,
            branch_id=int(branch_id) if branch_id else None,
            city_name=city_name or None,
            status=status or None,
            salary=float(salary) if salary else None,
            hours_work=float(hours_work) if hours_work else None,
            city_id=int(city_id) if city_id else None,
            work_id=int(work_id) if work_id else None
        )

        return RedirectResponse(
            url="/employees?message=Employee updated successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/employees?message={str(e)}&message_type=error",
            status_code=303
        )


# =====================================
# DELETE EMPLOYEE
# =====================================

@router.post("/employees/delete")
def delete_employee_route(
    employee_id: int = Form(...)
):

    try:

        delete_employee(employee_id)

        return RedirectResponse(
            url="/employees?message=Employee deleted successfully&message_type=success",
            status_code=303
        )

    except Exception as e:

        return RedirectResponse(
            url=f"/employees?message={str(e)}&message_type=error",
            status_code=303
        )