from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import schemas, crud
from ..deps import get_db

router = APIRouter(prefix="/api/forms", tags=["Wheel Specifications"])


# post route
@router.post("/wheel-specifications", response_model=schemas.WheelSpecificationResponse, status_code=201)
def create_wheel_specification(data: schemas.WheelSpecificationCreate, db: Session = Depends(get_db)):
    db_obj = crud.create_wheel_specification(db, data)

    return {
        "success": True,
        "message": "Wheel Specification submitted successfully.",
        "data": {
            "formNumber": db_obj.formNumber,
            "submittedBy": db_obj.submittedBy,
            "submittedDate": db_obj.submittedDate,
            "status": db_obj.status
        }
    }


# get route
@router.get("/wheel-specifications", response_model=schemas.WheelSpecificationListResponse)
def get_wheel_specification(
    formNumber: str | None = None,
    submittedBy: str | None = None,
    submittedDate: str | None = None,
    db: Session = Depends(get_db)
):
    results = crud.get_wheel_specifications(db, formNumber, submittedBy, submittedDate)

    return {
        "success": True,
        "message": "Filtered wheel specification forms fetched successfully.",
        "data": results
    }


