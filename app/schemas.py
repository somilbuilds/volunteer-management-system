from datetime import date

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class AdminCreate(BaseModel):
    """Validate admin registration details."""

    username: str = Field(..., min_length=3, max_length=100)
    password: str = Field(..., min_length=8)


class AdminRead(BaseModel):
    """Return public admin details."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    username: str


class Token(BaseModel):
    """Return JWT access token details."""

    access_token: str
    token_type: str = "bearer"


class VolunteerBase(BaseModel):
    """Validate shared volunteer fields."""

    name: str = Field(..., min_length=1, max_length=150)
    email: EmailStr
    phone: str = Field(..., min_length=5, max_length=30)
    city: str = Field(..., min_length=1, max_length=100)
    skills: str = Field(..., min_length=1)
    joined_date: date
    is_active: bool = True


class VolunteerCreate(VolunteerBase):
    """Validate volunteer creation details."""


class VolunteerUpdate(BaseModel):
    """Validate optional volunteer update details."""

    name: str | None = Field(default=None, min_length=1, max_length=150)
    email: EmailStr | None = None
    phone: str | None = Field(default=None, min_length=5, max_length=30)
    city: str | None = Field(default=None, min_length=1, max_length=100)
    skills: str | None = Field(default=None, min_length=1)
    joined_date: date | None = None
    is_active: bool | None = None


class VolunteerRead(VolunteerBase):
    """Return volunteer details from the database."""

    model_config = ConfigDict(from_attributes=True)

    id: int
