from pydantic import BaseModel, Field, EmailStr, conint, constr, field_validator


class User(BaseModel):
    name: str
    age: int = Field(..., gt=0, le=120)  # age must be between 1 and 120

    @field_validator("name")
    def name_must_not_be_empty(cls, v):
        if not v:
            raise ValueError("Name must not be empty")
        return v


class UserRegister(BaseModel):
    email: EmailStr
    username: constr(
        min_length=3, max_length=50, pattern=r"^[a-zA-Z0-9_]+$"
    )  # alphanumeric + underscore only
    age: conint(gt=0, le=120)  # age must be between 1 and 120

    @field_validator("username")
    def username_no_spaces(cls, v):
        if " " in v:
            raise ValueError("Username must not contain spaces")
        return v

