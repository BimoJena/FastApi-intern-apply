from sqlalchemy.orm import Session
from . import models, schemas


# Create POST Controller Logic
def create_wheel_specification(db: Session, data: schemas.WheelSpecificationCreate):
    db_obj = models.WheelSpecification(
        formNumber=data.formNumber,
        submittedBy=data.submittedBy,
        submittedDate=data.submittedDate,
        fields=data.fields,
        status="Saved"
    )
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

# Fetch (GET with filters)
def get_wheel_specifications(
        db: Session,
        formNumber: str | None = None,
        submittedBy: str | None = None,
        submittedDate: str | None = None
):
    query = db.query(models.WheelSpecification)

    if formNumber:
        query = query.filter(models.WheelSpecification.formNumber == formNumber)
    
    if submittedBy:
        query = query.filter(models.WheelSpecification.submittedBy == submittedBy)

    if submittedDate:
        query = query.filter(models.WheelSpecification.submittedDate == submittedDate)
    
    return query.all()

