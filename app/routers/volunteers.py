import csv
from io import StringIO

from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.orm import Session

from app import auth, models, schemas
from app.database import get_db

router = APIRouter(
    prefix="/volunteers",
    tags=["volunteers"],
    dependencies=[Depends(auth.get_current_admin)],
)


def _get_volunteer_or_404(volunteer_id: int, db: Session) -> models.Volunteer:
    """Fetch a volunteer by ID or raise a not found error."""
    volunteer = db.query(models.Volunteer).filter(models.Volunteer.id == volunteer_id).first()
    if volunteer is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Volunteer not found.",
        )
    return volunteer


def _ensure_unique_email(db: Session, email: str, volunteer_id: int | None = None) -> None:
    """Ensure no other volunteer is using the given email address."""
    query = db.query(models.Volunteer).filter(models.Volunteer.email == email)
    if volunteer_id is not None:
        query = query.filter(models.Volunteer.id != volunteer_id)
    if query.first():
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A volunteer with this email already exists.",
        )


@router.post("", response_model=schemas.VolunteerRead, status_code=status.HTTP_201_CREATED)
def create_volunteer(
    volunteer_in: schemas.VolunteerCreate,
    db: Session = Depends(get_db),
):
    """Create a new volunteer record."""
    _ensure_unique_email(db, volunteer_in.email)
    volunteer = models.Volunteer(**volunteer_in.model_dump())
    db.add(volunteer)
    db.commit()
    db.refresh(volunteer)
    return volunteer


@router.get("", response_model=list[schemas.VolunteerRead])
def list_volunteers(
    city: str | None = None,
    skill: str | None = None,
    is_active: bool | None = None,
    db: Session = Depends(get_db),
):
    """List volunteers with optional city, skill, and active status filters."""
    query = db.query(models.Volunteer)
    if city:
        query = query.filter(models.Volunteer.city.ilike(f"%{city}%"))
    if skill:
        query = query.filter(models.Volunteer.skills.ilike(f"%{skill}%"))
    if is_active is not None:
        query = query.filter(models.Volunteer.is_active == is_active)
    return query.order_by(models.Volunteer.id).all()


@router.get("/export/csv")
def export_volunteers_csv(db: Session = Depends(get_db)):
    """Export all volunteers as a downloadable CSV file."""
    volunteers = db.query(models.Volunteer).order_by(models.Volunteer.id).all()
    output = StringIO()
    writer = csv.writer(output)
    writer.writerow(["id", "name", "email", "phone", "city", "skills", "joined_date", "is_active"])
    for volunteer in volunteers:
        writer.writerow(
            [
                volunteer.id,
                volunteer.name,
                volunteer.email,
                volunteer.phone,
                volunteer.city,
                volunteer.skills,
                volunteer.joined_date.isoformat(),
                volunteer.is_active,
            ]
        )

    headers = {"Content-Disposition": "attachment; filename=volunteers.csv"}
    return Response(content=output.getvalue(), media_type="text/csv", headers=headers)


@router.get("/{volunteer_id}", response_model=schemas.VolunteerRead)
def get_volunteer(volunteer_id: int, db: Session = Depends(get_db)):
    """Return a single volunteer by ID."""
    return _get_volunteer_or_404(volunteer_id, db)


@router.put("/{volunteer_id}", response_model=schemas.VolunteerRead)
def update_volunteer(
    volunteer_id: int,
    volunteer_in: schemas.VolunteerUpdate,
    db: Session = Depends(get_db),
):
    """Update an existing volunteer record."""
    volunteer = _get_volunteer_or_404(volunteer_id, db)
    update_data = volunteer_in.model_dump(exclude_unset=True)
    if "email" in update_data:
        _ensure_unique_email(db, update_data["email"], volunteer_id=volunteer_id)

    for field, value in update_data.items():
        setattr(volunteer, field, value)

    db.commit()
    db.refresh(volunteer)
    return volunteer


@router.delete("/{volunteer_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_volunteer(volunteer_id: int, db: Session = Depends(get_db)):
    """Delete a volunteer record by ID."""
    volunteer = _get_volunteer_or_404(volunteer_id, db)
    db.delete(volunteer)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)
