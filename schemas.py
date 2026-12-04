from pydantic import BaseModel, EmailStr, ConfigDict


class StudentCreate(BaseModel):

    name: str

    email: EmailStr

    age: int

    course: str


class StudentResponse(StudentCreate):

    id: int

    model_config = ConfigDict(from_attributes=True)