from fastapi import APIRouter

router = APIRouter(prefix="/student")

@router.get("/")
def get_student():
    return{
        "message": "list of student"
    }


@router.post("/")
def post_student():
    return{
        "message": "student added"
    }


@router.get("/{id}")
def get_student(id: int):
    return{
        "message": "student id is this"
    }