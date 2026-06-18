from datetime import datetime

from pydantic import BaseModel

from app.schemas.course import CourseResponse
from app.schemas.user import UserResponse


class CertificateResponse(BaseModel):
    id: int
    user_id: int
    course_id: int
    certificate_no: str
    issued_at: datetime
    user: UserResponse | None = None
    course: CourseResponse | None = None

    model_config = {"from_attributes": True}


class CertificateDetailResponse(CertificateResponse):
    pass
