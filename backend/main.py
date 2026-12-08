from fastapi import Request
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from fastapi import Depends
import secrets
from fastapi import FastAPI, Path, HTTPException, Query
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal, Optional
import json
from routers import users, forecast  # import router


app=FastAPI()

# Simple in-memory user store (for demo)
USERS = {
    "admin": "admin123",
    "doctor": "docpass",
    "jsp": "jsp"
}

# Simple token for demo (in production, use JWT)
FAKE_TOKEN = "mysecrettoken"

# /login endpoint
@app.post("/login")
async def login(credentials: dict):
    username = credentials.get("username")
    password = credentials.get("password")
    if not username or not password:
        raise HTTPException(status_code=400, detail="Username and password required")
    # Constant-time comparison for security
    if username in USERS and secrets.compare_digest(USERS[username], password):
        return {"token": FAKE_TOKEN}
    raise HTTPException(status_code=401, detail="Invalid username or password")




# Enable CORS to allow frontend to communicate with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins (for development)
    allow_credentials=True,
    allow_methods=["*"],  # Allows all HTTP methods (GET, POST, PUT, DELETE)
    allow_headers=["*"],  # Allows all headers
)



app.include_router(users.router)
app.include_router(forecast.router)

class Patient(BaseModel):
    id: Annotated[str, Field(..., description='ID of the patient', examples=['P001'])]
    name: Annotated[str, Field(..., description='Name of the patient')]
    city: Annotated[str, Field(..., description='City where the patient is living')]
    age: Annotated[int, Field(..., gt=0, lt=120, description='Age of the patient')]
    gender: Annotated[Literal['male', 'female', 'others'], Field(..., description='Gender of the patient')]
    height: Annotated[float, Field(..., gt=0, description='Height of the patient in mtrs')]
    weight: Annotated[float, Field(..., gt=0, description='Weight of the patient in kgs')]

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight/(self.height**2),2)
        return bmi
    
    @computed_field
    @property
    def verdict(self) -> str:

        if self.bmi < 18.5:
            return 'Underweight'
        elif self.bmi < 25:
            return 'Normal'
        elif self.bmi < 30:
            return 'Normal'
        else:
            return 'Obese'


class PatientUpdate(BaseModel):
    name: Annotated[Optional[str], Field(default=None)]
    city: Annotated[Optional[str], Field(default=None)]
    age: Annotated[Optional[int], Field(default=None, gt=0)]
    gender: Annotated[Optional[Literal['male', 'female']], Field(default=None)]
    height: Annotated[Optional[float], Field(default=None, gt=0)]
    weight: Annotated[Optional[float], Field(default=None, gt=0)]


def load_data():
    with open('data/patients.json', 'r') as f:
        data = json.load(f)

    return data


def save_data(data):
    with open('data/patients.json', 'w') as f:
        json.dump(data, f)
        

@app.get("/", summary="Health check")
def health():
    """Returns a message confirming the API is running."""
    return {"message": "Patient Management System API is running"}

@app.get('/about',summary="About the API")
def about():
    '''Returns a message about the API functionality.'''
    return {'message': 'A fully functional API to manage your patient records'}

@app.get('/view', summary="View all patients")
def view():
    '''Returns all patient records as a list of dictionaries.'''
    data = load_data()
    return data

@app.get('/patient/{patient_id}', summary="View a specific patient")
def view_patient(patient_id: str = Path(..., description='ID of the patient in the DB', example='P001')):
    '''Returns the details of a specific patient by ID.'''
    # load all the patients
    data = load_data()
    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404, detail='Patient not found')

@app.get('/sort', summary="Sort patients")
def sort_patients(sort_by: str = Query(..., description='Sort on the basis of height, weight or bmi'), order: str = Query('asc', description='sort in asc or desc order')):
    '''Returns the list of patients sorted by the specified field and order.'''
    valid_fields = ['height', 'weight', 'bmi']
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f'Invalid field select from {valid_fields}')
    if order not in ['asc', 'desc']:
        raise HTTPException(status_code=400, detail='Invalid order select between asc and desc')
    data = load_data()
    sort_order = True if order=='desc' else False
    sorted_data = sorted(data.values(), key=lambda x: x.get(sort_by, 0), reverse=sort_order)
    return sorted_data


@app.post('/create', summary="Create a new patient")
def create_patient(patient: Patient):
    '''Creates a new patient record.'''
    # load existing data
    data = load_data()
    # check if the patient already exists
    if patient.id in data:
        raise HTTPException(status_code=400, detail='Patient already exists')
    # new patient add to the database
    data[patient.id] = patient.model_dump(exclude=['id'])
    # save into the json file
    save_data(data)
    return JSONResponse(status_code=201, content={'message':'patient created successfully'})


@app.put('/edit/{patient_id}', summary="Edit an existing patient")
def update_patient(patient_id: str, patient_update: PatientUpdate):
    '''Updates an existing patient record.'''
    data = load_data()
    if patient_id not in data:
        raise HTTPException(status_code=404, detail='Patient not found')
    existing_patient_info = data[patient_id]
    updated_patient_info = patient_update.model_dump(exclude_unset=True)
    for key, value in updated_patient_info.items():
        existing_patient_info[key] = value
    #existing_patient_info -> pydantic object -> updated bmi + verdict
    existing_patient_info['id'] = patient_id
    patient_pydandic_obj = Patient(**existing_patient_info)
    #-> pydantic object -> dict
    existing_patient_info = patient_pydandic_obj.model_dump(exclude='id')
    # add this dict to data
    data[patient_id] = existing_patient_info
    # save data
    save_data(data)
    return JSONResponse(status_code=200, content={'message':'patient updated'})


@app.delete('/delete/{patient_id}', summary="Delete a patient")
def delete_patient(patient_id: str):
    '''Deletes a patient record by ID.'''   
    # load data
    data = load_data()
    if patient_id not in data:
        raise HTTPException(status_code=404, detail='Patient not found')
    del data[patient_id]
    save_data(data)
    return JSONResponse(status_code=200, content={'message':'patient deleted'})

