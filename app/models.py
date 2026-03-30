from pydantic import BaseModel, Field, EmailStr, BeforeValidator
from typing import Optional, Annotated

# Create a custom type that converts MongoDB's ObjectId to a string
PyObjectId = Annotated[str, BeforeValidator(str)]

# 1. Base Model: Shared properties
class UserBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=50, description="Full name of the user")
    email: EmailStr = Field(..., description="A valid email address")
    age: Optional[int] = Field(None, gt=0, lt=120, description="Age must be between 1 and 119")

class UserCreate(UserBase):
    pass

class UserUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=2, max_length=50)
    email: Optional[EmailStr] = None
    age: Optional[int] = Field(None, gt=0, lt=120)

# 4. Response Model
class UserResponse(UserBase):
    # USE THE NEW TYPE HERE
    id: PyObjectId = Field(alias="_id")

    model_config = {
        "populate_by_name": True,
        "json_schema_extra": {
            "example": {
                "id": "60d5ec49f1b2c8a5f8e5c1a2",
                "name": "Jane Doe",
                "email": "jane.doe@example.com",
                "age": 28
            }
        }
    }