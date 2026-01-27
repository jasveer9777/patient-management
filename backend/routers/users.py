from fastapi import APIRouter

router = APIRouter(prefix="/users", tags=["Users"])

# GET example
@router.get("/")
def list_users():
    return {"message": "List of users"}

# GET with path parameter
@router.get("/{user_id}")
def get_user(user_id: int):
    return {"message": f"User with id {user_id}"}

# POST example
@router.post("/create")
def create_user(name: str):
    return {"message": f"User '{name}' created successfully!"}
