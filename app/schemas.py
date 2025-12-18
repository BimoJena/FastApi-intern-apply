from pydantic import BaseModel
from datetime import date
from typing import Dict, Any, List

# POST Request Schema
class WheelSpecificationCreate(BaseModel):
    formNumber: str
    submittedBy: str
    submittedDate: date
    fields: Dict[str, Any]

# POST Response Data
class WheelSpecificationData(BaseModel):
    formNumber: str
    submittedBy: str
    submittedDate: date
    status: str

    class Config:
        orm_mode = True

# POST Full Response
class WheelSpecificationResponse(BaseModel):
    success: bool
    message: str
    data: WheelSpecificationData

# GET Response (Single item)
class WheelSpecificationOut(BaseModel):
    formNumber: str
    submittedBy: str
    submittedDate: date
    fields: Dict[str, Any]

    class Config:
        orm_mode = True

# GET Full Response
class WheelSpecificationListResponse(BaseModel):
    success: bool
    message: str
    data: List[WheelSpecificationOut]

    