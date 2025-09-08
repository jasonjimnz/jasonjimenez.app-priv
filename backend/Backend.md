# Backend Development Guide

This guide provides instructions for working with the backend of this project, including creating database models, endpoints, and handling data validation and JWT authentication.

---

## 1. Creating a Database Model

1. **Define the Model**
   - Go to `backend/app/models/`.
   - Create a new file (e.g., `item.py`) or add to an existing one.
   - Use SQLAlchemy for model definitions. Example:
     ```python
     from sqlalchemy import Column, Integer, String
     from .database import Base

     class Item(Base):
         __tablename__ = "items"
         id = Column(Integer, primary_key=True, index=True)
         name = Column(String, index=True)
         description = Column(String, index=True)
     ```

2. **Create a Pydantic Schema**
   - In `backend/app/models/schemas.py`, define a schema for data validation:
     ```python
     from pydantic import BaseModel

     class ItemCreate(BaseModel):
         name: str
         description: str
     ```

---

## 2. Creating a New Endpoint

1. **Create a Route File**
   - In `backend/app/`, create a new file (e.g., `routes_item.py`).

2. **Define the Endpoint**
   - Use FastAPI's `APIRouter`:
     ```python
     from fastapi import APIRouter, Depends, HTTPException
     from sqlalchemy.orm import Session
     from .models import schemas, crud
     from .models.database import get_db

     router = APIRouter()

     @router.post("/items/", response_model=schemas.ItemCreate)
     def create_item(item: schemas.ItemCreate, db: Session = Depends(get_db)):
         return crud.create_item(db=db, item=item)
     ```

3. **Register the Router**
   - In `backend/app/main.py`, include the new router:
     ```python
     from .routes_item import router as item_router
     app.include_router(item_router)
     ```

---

## 3. Creating an Endpoint that Uses the Model

1. **CRUD Functions**
   - In `backend/app/models/crud.py`, add functions to interact with the model:
     ```python
     from . import models, schemas
     from sqlalchemy.orm import Session

     def create_item(db: Session, item: schemas.ItemCreate):
         db_item = models.Item(**item.dict())
         db.add(db_item)
         db.commit()
         db.refresh(db_item)
         return db_item
     ```

2. **Use CRUD in Endpoint**
   - As shown above, call the CRUD function in your route.

---

## 4. Sending and Validating Data

- Use Pydantic schemas for request and response validation.
- Example request body for creating an item:
  ```json
  {
    "name": "Sample Item",
    "description": "A description."
  }
  ```
- FastAPI will automatically validate incoming data against the schema.

---

## 5. Verifying JWT (Authentication)

1. **Dependency for JWT Verification**
   - In `backend/app/routes_auth.py` or a dedicated `auth.py`, define a dependency:
     ```python
     from fastapi import Depends, HTTPException, status
     from fastapi.security import OAuth2PasswordBearer
     from jose import JWTError, jwt

     oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

     def verify_jwt_token(token: str = Depends(oauth2_scheme)):
         try:
             payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
             # Optionally, extract user info from payload
         except JWTError:
             raise HTTPException(
                 status_code=status.HTTP_401_UNAUTHORIZED,
                 detail="Could not validate credentials",
                 headers={"WWW-Authenticate": "Bearer"},
             )
     ```

2. **Protect Endpoints**
   - Add the dependency to your route:
     ```python
     @router.get("/protected/")
     def protected_route(current_user: str = Depends(verify_jwt_token)):
         return {"message": "You are authenticated!"}
     ```

---

## References
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [Pydantic Documentation](https://docs.pydantic.dev/)
- [Python-Jose JWT](https://python-jose.readthedocs.io/en/latest/)
