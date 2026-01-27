from fastapi import Request
from fastapi import Depends
from fastapi import FastAPI, Path, HTTPException, Query
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field, computed_field
from typing import Annotated, Literal, Optional
import json
from routers import users, forecast  # import router
from sqlalchemy.orm import Session
from database import get_db, init_db, PatientDB
from contextlib import asynccontextmanager

# Lifespan event handler
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    init_db()
    print("Database initialized successfully!")
    yield
    # Shutdown (if needed)
    print("Application shutting down")

app=FastAPI(lifespan=lifespan)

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


# Helper function to convert DB model to Pydantic model with computed fields
def db_patient_to_pydantic(db_patient: PatientDB) -> Patient:
    return Patient(
        id=db_patient.id,
        name=db_patient.name,
        city=db_patient.city,
        age=db_patient.age,
        gender=db_patient.gender,
        height=db_patient.height,
        weight=db_patient.weight
    )


# Old JSON-based functions - REPLACED WITH DATABASE
# def load_data():
#     with open('data/patients.json', 'r') as f:
#         data = json.load(f)
#     return data

# def save_data(data):
#     with open('data/patients.json', 'w') as f:
#         json.dump(data, f)
    

@app.get("/")
def hello():
    return {'message':'Patient Management System API'}

@app.get('/about')
def about():
    return {'message': 'A fully functional API to manage your patient records'}

@app.get('/view')
def view(db: Session = Depends(get_db)):
    # Query all patients from database
    patients = db.query(PatientDB).all()
    
    # Convert to dictionary format matching original JSON structure
    result = {}
    for patient in patients:
        patient_pydantic = db_patient_to_pydantic(patient)
        result[patient.id] = patient_pydantic.model_dump(exclude=['id'])
    
    return result

@app.get('/patient/{patient_id}')
def view_patient(patient_id: str = Path(..., description='ID of the patient in the DB', examples=['P001']), db: Session = Depends(get_db)):
    # Query patient from database
    patient = db.query(PatientDB).filter(PatientDB.id == patient_id).first()
    
    if not patient:
        raise HTTPException(status_code=404, detail='Patient not found')
    
    # Convert to pydantic model to get computed fields
    patient_pydantic = db_patient_to_pydantic(patient)
    return patient_pydantic.model_dump(exclude=['id'])

@app.get('/sort')
def sort_patients(sort_by: str = Query(..., description='Sort on the basis of height, weight or bmi'), order: str = Query('asc', description='sort in asc or desc order'), db: Session = Depends(get_db)):
    valid_fields = ['height', 'weight', 'bmi']
    if sort_by not in valid_fields:
        raise HTTPException(status_code=400, detail=f'Invalid field select from {valid_fields}')
    if order not in ['asc', 'desc']:
        raise HTTPException(status_code=400, detail='Invalid order select between asc and desc')
    
    # Query all patients from database
    patients = db.query(PatientDB).all()
    
    # Convert to pydantic models to get computed BMI
    patients_with_computed = [db_patient_to_pydantic(p) for p in patients]
    
    # Sort based on the field
    sort_order = True if order=='desc' else False
    sorted_data = sorted(patients_with_computed, key=lambda x: getattr(x, sort_by), reverse=sort_order)
    
    # Convert to dict format
    return [p.model_dump() for p in sorted_data]


@app.post('/create')
def create_patient(patient: Patient, db: Session = Depends(get_db)):
    # Check if the patient already exists in database
    existing_patient = db.query(PatientDB).filter(PatientDB.id == patient.id).first()
    if existing_patient:
        raise HTTPException(status_code=400, detail='Patient already exists')
    
    # Create new patient in database
    new_patient = PatientDB(
        id=patient.id,
        name=patient.name,
        city=patient.city,
        age=patient.age,
        gender=patient.gender,
        height=patient.height,
        weight=patient.weight
    )
    
    db.add(new_patient)
    db.commit()
    db.refresh(new_patient)
    
    return JSONResponse(status_code=201, content={'message':'patient created successfully'})


@app.put('/edit/{patient_id}')
def update_patient(patient_id: str, patient_update: PatientUpdate, db: Session = Depends(get_db)):
    # Find patient in database
    db_patient = db.query(PatientDB).filter(PatientDB.id == patient_id).first()
    if not db_patient:
        raise HTTPException(status_code=404, detail='Patient not found')
    
    # Update only provided fields
    update_data = patient_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(db_patient, key, value)
    
    db.commit()
    db.refresh(db_patient)
    
    return JSONResponse(status_code=200, content={'message':'patient updated'})


@app.delete('/delete/{patient_id}')
def delete_patient(patient_id: str, db: Session = Depends(get_db)):
    # Find patient in database
    db_patient = db.query(PatientDB).filter(PatientDB.id == patient_id).first()
    if not db_patient:
        raise HTTPException(status_code=404, detail='Patient not found')
    
    db.delete(db_patient)
    db.commit()
    
    return JSONResponse(status_code=200, content={'message':'patient deleted'})


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
