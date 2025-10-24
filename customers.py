import os
import uuid
from datetime import datetime
from typing import Optional, Literal

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File, Query
from sqlalchemy.orm import Session
from sqlalchemy import or_
from passlib.context import CryptContext

from schemas import UserOut, UsersPage, UserUpdate, UserResponse
from models import User
from auth import get_db, get_current_user, require_admin

router = APIRouter(
    prefix="/users",
    tags=["users"]
)

pwd_context = CryptContext(schemes=["argon2", "bcrypt"], deprecated="auto")

# File upload configuration
ALLOWED_EXTENSIONS = {".jpg", ".jpeg", ".png"}
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB
UPLOAD_DIR = "uploads"


@router.get("/me", response_model=UserResponse)
def get_profile(current_user: User = Depends(get_current_user)):
    """Get current user's profile."""
    return current_user


@router.put("/me", response_model=UserOut)
def update_profile(
    payload: UserUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """Update current user's profile."""
    data = payload.model_dump(exclude_unset=True)
    
    if "password" in data and data["password"]:
        # Truncate password for compatibility and hash
        password = data.pop("password")[:72]
        current_user.password = pwd_context.hash(password)

    # Update other fields
    for key, value in data.items():
        if hasattr(current_user, key):
            setattr(current_user, key, value)

    db.commit()
    db.refresh(current_user)
    return current_user


@router.post("/me/upload")
async def upload_profile_picture(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """Upload profile picture with security validations."""
    # Validate file type
    if not file.content_type or not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="Only image files are allowed")
    
    # Validate file extension
    file_ext = os.path.splitext(file.filename or "")[1].lower()
    if file_ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=400, detail=f"Only {', '.join(ALLOWED_EXTENSIONS)} files are allowed")
    
    # Read and validate file size
    content = await file.read()
    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(status_code=400, detail="File size too large (max 5MB)")
    
    # Create user-specific directory
    user_dir = os.path.join(UPLOAD_DIR, f"user_{current_user.id}")
    os.makedirs(user_dir, exist_ok=True)
    
    # Create secure filename
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    secure_filename = f"{timestamp}_{uuid.uuid4()}{file_ext}"
    file_path = os.path.join(user_dir, secure_filename)
    
    # Save file
    try:
        with open(file_path, "wb") as f:
            f.write(content)
    except Exception as e:
        raise HTTPException(status_code=500, detail="Failed to save file")
    
    # Update user profile
    current_user.profile_picture = file_path
    db.commit()
    
    return {
        "message": "Profile picture uploaded successfully", 
        "path": f"/static/user_{current_user.id}/{secure_filename}"
    }


@router.get("/userlist", response_model=UsersPage, dependencies=[Depends(require_admin)])
def list_users(
    db: Session = Depends(get_db),
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(20, ge=1, le=100, description="Items per page"),
    search: Optional[str] = Query(None, description="Search username or email"),
    role: Optional[Literal["admin", "user"]] = Query(None, description="Filter by role"),
    sort: Literal["created_at", "username", "email", "updated_at"] = Query("created_at", description="Sort field"),
    order: Literal["asc", "desc"] = Query("desc", description="Sort order"),
):
    """List all users with pagination and filtering (Admin only)."""
    query = db.query(User)

    # Apply search filter
    if search:
        search_pattern = f"%{search}%"
        query = query.filter(
            or_(
                User.username.ilike(search_pattern), 
                User.email.ilike(search_pattern)
            )
        )
    
    # Apply role filter
    if role:
        query = query.filter(User.role == role)

    # Get total count
    total = query.count()

    # Apply sorting
    sort_column = getattr(User, sort)
    if order == "desc":
        sort_column = sort_column.desc()
    query = query.order_by(sort_column)

    # Apply pagination
    offset = (page - 1) * page_size
    items = query.offset(offset).limit(page_size).all()

    return UsersPage(
        total=total, 
        page=page, 
        page_size=page_size, 
        items=items
    )


@router.put("/{user_id}/role", response_model=UserOut, dependencies=[Depends(require_admin)])
def change_user_role(
    user_id: int, 
    role: Literal["admin", "user"], 
    db: Session = Depends(get_db)
):
    """Change user role (Admin only)."""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    user.role = role
    db.commit()
    db.refresh(user)
    return user


@router.delete("/{user_id}", status_code=204, dependencies=[Depends(require_admin)])
def delete_user(user_id: int, db: Session = Depends(get_db)):
    """Delete a user (Admin only)."""
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    
    db.delete(user)
    db.commit()
    return