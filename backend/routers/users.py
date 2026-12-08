from fastapi import APIRouter

router = APIRouter(prefix="/users", tags=["Users"])

# GET example
@router.get("/", summary="List all users")
def list_users():
    '''Returns a list of all users.'''
    return {"message": "List of users"}

# GET with path parameter
@router.get("/{user_id}", summary="Get a specific user")
def get_user(user_id: int):
    '''Returns the details of a specific user by ID.'''
    return {"message": f"User with id {user_id}"}

# POST example
@router.post("/create", summary="Create a new user")
def create_user(name: str):
    '''Creates a new user with the given name.'''
    return {"message": f"User '{name}' created successfully!"}
