from fastapi import APIRouter, Depends

from core.security import get_current_user, require_admin

router = APIRouter()


@router.get("/courses")
def get_courses(current_user: dict = Depends(get_current_user)):
    return {
        "items": [
            {"id": 1, "name": "FastAPI Basic"},
            {"id": 2, "name": "FastAPI Security"},
        ]
    }


@router.delete("/admin/courses/{course_id}")
def delete_course(course_id: int, current_user: dict = Depends(require_admin)):
    return {
        "message": f"Course {course_id} has been deleted",
        "deleted_by": current_user["username"],
    }
