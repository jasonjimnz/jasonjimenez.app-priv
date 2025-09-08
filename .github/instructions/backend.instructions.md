---
applyTo: 'backend/**'
---
#### Backend
- To add a new database model:
    1. Create a SQLAlchemy model in `backend/app/models/`.
    2. Add a Pydantic schema in `backend/app/models/schemas.py`.
    3. Add CRUD functions in `backend/app/models/crud.py`.
    4. Create or update a route file in `backend/app/` and register it in `backend/app/main.py`.
- To add authentication, use JWT verification as shown in `Backend.md`.
- Use Pydantic schemas for request/response validation.
- Use SQLAlchemy ORM for database interactions.
- Ensure to handle exceptions and edge cases appropriately.