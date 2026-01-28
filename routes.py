from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
from resources import ResourceManager

from middleware.application_middleware import default_dependency
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Global resource manager instance
resource_manager = ResourceManager()

def get_resource_manager():
    return resource_manager

@router.put('/courses/course_id/')
async def put_courses_course_id(request: Request, raw_data: schemas.PutCoursesCourseId, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.put_courses_course_id(request, db, resources, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/students/student_id/')
async def get_students_student_id(request: Request, query: schemas.GetStudentsStudentIdQueryParams = Depends(), db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.get_students_student_id(request, db, resources, query.student_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/students/student_id/')
async def delete_students_student_id(request: Request, query: schemas.DeleteStudentsStudentIdQueryParams = Depends(), db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.delete_students_student_id(request, db, resources, query.student_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/enrollments/enrollment_id/')
async def delete_enrollments_enrollment_id(request: Request, query: schemas.DeleteEnrollmentsEnrollmentIdQueryParams = Depends(), db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.delete_enrollments_enrollment_id(request, db, resources, query.enrollment_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/enrollments/')
async def get_enrollments(request: Request, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.get_enrollments(request, db, resources)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/courses/course_id/')
async def get_courses_course_id(request: Request, query: schemas.GetCoursesCourseIdQueryParams = Depends(), db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.get_courses_course_id(request, db, resources, query.course_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/enrollments/')
async def post_enrollments(request: Request, raw_data: schemas.PostEnrollments, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.post_enrollments(request, db, resources, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/students/student_id/')
async def put_students_student_id(request: Request, raw_data: schemas.PutStudentsStudentId, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.put_students_student_id(request, db, resources, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/enrollments/enrollment_id/')
async def put_enrollments_enrollment_id(request: Request, raw_data: schemas.PutEnrollmentsEnrollmentId, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.put_enrollments_enrollment_id(request, db, resources, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/students/')
async def get_students(request: Request, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.get_students(request, db, resources)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/courses/')
async def get_courses(request: Request, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.get_courses(request, db, resources)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/enrollments/enrollment_id/')
async def get_enrollments_enrollment_id(request: Request, query: schemas.GetEnrollmentsEnrollmentIdQueryParams = Depends(), db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.get_enrollments_enrollment_id(request, db, resources, query.enrollment_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/enrollment/student_id')
async def get_enrollment_student_id(request: Request, query: schemas.GetEnrollmentStudentIdQueryParams = Depends(), db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.get_enrollment_student_id(request, db, resources, query.id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/students/')
async def post_students(request: Request, raw_data: schemas.PostStudents, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.post_students(request, db, resources, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/courses/')
async def post_courses(request: Request, raw_data: schemas.PostCourses, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.post_courses(request, db, resources, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/image')
async def post_image(request: Request, image_upload: UploadFile, db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.post_image(request, db, resources, image_upload)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/courses/course_id/')
async def delete_courses_course_id(request: Request, query: schemas.DeleteCoursesCourseIdQueryParams = Depends(), db: Session = Depends(get_db), resources: ResourceManager = Depends(get_resource_manager), protected_deps_1: dict = Depends(default_dependency)):
    try:
        return await service.delete_courses_course_id(request, db, resources, query.course_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

