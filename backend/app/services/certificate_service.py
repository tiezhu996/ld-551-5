import uuid

from sqlalchemy.orm import Session, joinedload

from app.exceptions.course import CourseNotFoundException
from app.models.certificate import Certificate
from app.models.course import Course
from app.models.enrollment import Enrollment
from app.models.user import User
from app.services.audit_service import AuditService


class CertificateService:
    @staticmethod
    def generate_certificate_no() -> str:
        return f"CERT-{uuid.uuid4().hex[:16].upper()}"

    @staticmethod
    def issue_certificate(db: Session, enrollment: Enrollment, ip_address: str | None = None) -> Certificate | None:
        existing = db.query(Certificate).filter_by(user_id=enrollment.user_id, course_id=enrollment.course_id).first()
        if existing:
            return None
        certificate = Certificate(
            user_id=enrollment.user_id,
            course_id=enrollment.course_id,
            certificate_no=CertificateService.generate_certificate_no(),
        )
        db.add(certificate)
        db.flush()
        AuditService.record(
            db,
            user_id=enrollment.user_id,
            action="CREATE",
            entity="Certificate",
            entity_id=str(certificate.id),
            after_data={
                "course_id": enrollment.course_id,
                "certificate_no": certificate.certificate_no,
            },
            ip_address=ip_address,
        )
        return certificate

    @staticmethod
    def list_user_certificates(db: Session, user: User) -> list[Certificate]:
        return (
            db.query(Certificate)
            .options(joinedload(Certificate.course).joinedload(Course.instructor))
            .filter(Certificate.user_id == user.id)
            .order_by(Certificate.issued_at.desc())
            .all()
        )

    @staticmethod
    def get_certificate(db: Session, user: User, certificate_id: int) -> Certificate:
        certificate = (
            db.query(Certificate)
            .options(joinedload(Certificate.course).joinedload(Course.instructor))
            .options(joinedload(Certificate.user))
            .filter(Certificate.id == certificate_id)
            .first()
        )
        if not certificate or certificate.user_id != user.id:
            raise CourseNotFoundException("证书不存在")
        return certificate
