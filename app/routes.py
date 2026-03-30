from fastapi import APIRouter, HTTPException, status
from typing import List
from bson import ObjectId
from bson.errors import InvalidId

# Import our database collection and Pydantic models
from .database import user_collection
from .models import UserCreate, UserUpdate, UserResponse

# Create a router instance. We prefix all routes here with "/users"
router = APIRouter(prefix="/users", tags=["Users"])

# --- Helper Function ---
def validate_object_id(id: str):
    """Validates if the provided string is a valid MongoDB ObjectId."""
    try:
        return ObjectId(id)
    except InvalidId:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid user ID format")

# --- 1. CREATE (POST) ---
@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(user: UserCreate):
    # Convert Pydantic model to a dictionary
    user_dict = user.model_dump()

    # check if user with the same email already exists
    existing_user = await user_collection.find_one({"email": user_dict["email"]})
    if existing_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User with this email already exists")

    # Insert into MongoDB
    new_user = await user_collection.insert_one(user_dict)
    
    # Fetch the created user back from the database to return it
    created_user = await user_collection.find_one({"_id": new_user.inserted_id})
    return created_user

# --- 2. READ ALL (GET) ---
@router.get("/", response_model=List[UserResponse])
async def get_users(limit: int = 100):
    # Fetch up to 'limit' users and convert the cursor to a list
    users = await user_collection.find().to_list(length=limit)
    return users

# --- 3. READ ONE (GET) ---
@router.get("/{id}", response_model=UserResponse)
async def get_user(id: str):
    obj_id = validate_object_id(id)
    user = await user_collection.find_one({"_id": obj_id})
    
    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return user

# --- 4. UPDATE (PUT) ---
@router.put("/{id}", response_model=UserResponse)
async def update_user(id: str, user_update: UserUpdate):
    obj_id = validate_object_id(id)
    
    # Exclude unset fields so we don't overwrite existing data with nulls
    update_data = user_update.model_dump(exclude_unset=True)
    
    if len(update_data) >= 1:
        update_result = await user_collection.update_one(
            {"_id": obj_id}, {"$set": update_data}
        )
        
        # If nothing was modified, it might mean the user wasn't found
        if update_result.matched_count == 0:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
            
    # Return the updated document
    updated_user = await user_collection.find_one({"_id": obj_id})
    if updated_user is None:
         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    return updated_user

# --- 5. DELETE (DELETE) ---
@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(id: str):
    obj_id = validate_object_id(id)
    delete_result = await user_collection.delete_one({"_id": obj_id})
    
    if delete_result.deleted_count == 0:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")