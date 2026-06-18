from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.core.database import get_db
from app.models.user import User
from app.schemas.certificate import CertificateDetailResponse, CertificateResponse
from app.services.certificate_service import CertificateService

router = APIRouter(prefix="/certificates", tags=["certificates"])


@router.get("", response_model=list[CertificateResponse])
def list_certificates(user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return CertificateService.list_user_certificates(db, user)


@router.get("/{certificate_id}", response_model=CertificateDetailResponse)
def get_certificate(certificate_id: int, user: User = Depends(get_current_user), db: Session = Depends(get_db)):
    return CertificateService.get_certificate(db, user, certificate_id)
