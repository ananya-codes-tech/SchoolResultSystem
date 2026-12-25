from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import calculate_results, publish_results
from .views import student_result
from .views import (
    AcademicYearViewSet,
    SchoolClassViewSet,
    SectionViewSet,
    StudentViewSet,
    StudentEnrollmentViewSet,
    SubjectViewSet,
    ExamViewSet,
    ExamSubjectViewSet,
    GradeViewSet,
    MarkViewSet,
    GraceMarkViewSet,
    SupplementaryExamViewSet,
    ResultHistoryViewSet,
)
urlpatterns = [
    path("results/calculate/", calculate_results),
    path("results/publish/", publish_results),
    path("results/student/<int:student_id>/", student_result),
    
    
]
router = DefaultRouter()

router.register(r'academic-years', AcademicYearViewSet)
router.register(r'classes', SchoolClassViewSet)
router.register(r'sections', SectionViewSet)
router.register(r'students', StudentViewSet)
router.register(r'enrollments', StudentEnrollmentViewSet)
router.register(r'subjects', SubjectViewSet)
router.register(r'exams', ExamViewSet)
router.register(r'exam-subjects', ExamSubjectViewSet)
router.register(r'grades', GradeViewSet)
router.register(r'marks', MarkViewSet)
router.register(r'grace-marks', GraceMarkViewSet)
router.register(r'supplementary-exams', SupplementaryExamViewSet)
router.register(r'result-history', ResultHistoryViewSet)

urlpatterns = [
    path('', include(router.urls)),
]