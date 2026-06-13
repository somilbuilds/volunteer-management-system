from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app import auth, models, schemas
from app.database import get_db

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=schemas.AdminRead, status_code=status.HTTP_201_CREATED)
def register_admin(admin_in: schemas.AdminCreate, db: Session = Depends(get_db)):
    """Register a new administrator account."""
    existing_admin = db.query(models.Admin).filter(models.Admin.username == admin_in.username).first()
    if existing_admin:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="An admin with this username already exists.",
        )

    admin = models.Admin(
        username=admin_in.username,
        hashed_password=auth.hash_password(admin_in.password),
    )
    db.add(admin)
    db.commit()
    db.refresh(admin)
    return admin


@router.post("/login", response_model=schemas.Token)
def login_admin(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):
    """Authenticate an administrator and return a JWT access token."""
    admin = auth.authenticate_admin(db, form_data.username, form_data.password)
    if not admin:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password.",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = auth.create_access_token(subject=admin.username)
    return schemas.Token(access_token=access_token)
