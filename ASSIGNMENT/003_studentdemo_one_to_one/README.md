# Student–Profile One-to-One FastAPI Project

## Relationship
One `Student` has zero or one `StudentProfile`; each profile belongs to exactly one student.

The one-to-one mapping is enforced in two places:
- `Student.profile` uses SQLAlchemy `relationship(..., uselist=False)`.
- `StudentProfile.student_id` has `unique=True`, so the database prevents two profiles from referencing the same student.

## Setup
1. Create a MySQL database:
   `CREATE DATABASE student_one_to_one_db;`
2. Create a virtual environment (optional but recommended).
3. Install dependencies:
   `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and set your MySQL credentials.
5. Run from the project root:
   `uvicorn main:app --reload`
6. Open Swagger: http://127.0.0.1:8000/docs

## Suggested Swagger test order
1. `POST /students/` — create a student.
   Example: `{"student_name":"Aman","age":21}`
2. `POST /profiles/` — create that student's profile.
   Example: `{"address":"Indore","phone":"9876543210","student_id":1}`
3. `GET /profiles/by-student/1` — fetch the profile through the student.
4. Try creating a second profile for the same student; expect HTTP 409.
5. Try a profile with an unknown student ID; expect HTTP 404.

## Main endpoints
- Students: create, list, get by ID, update, delete.
- Profiles: create, list, get by profile ID, get by student ID, update, delete.

## Notes
- `Base.metadata.create_all()` creates missing tables; it does not migrate existing table structures.
- Deleting a student also deletes its profile through ORM `cascade="all, delete-orphan"`.
- For production, use migrations (for example Alembic), environment-managed secrets, input validation, and explicit transaction error handling.
