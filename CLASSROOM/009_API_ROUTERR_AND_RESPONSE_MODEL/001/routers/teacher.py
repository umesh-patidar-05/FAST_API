from fastapi import APIRouter

router = APIRouter(prefix= "/teachers")

@router.get("/")
def get_teachers():

    return{
        "message": "display all teachers"
    }


@router.post("/")
def create_teacher():
    return{
        "message": "teacher added"
    }

