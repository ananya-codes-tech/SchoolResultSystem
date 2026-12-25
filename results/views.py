from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .utils import calculate_result
from .models import Mark

from .models import (
    AcademicYear,
    SchoolClass,
    Section,
    Student,
    StudentEnrollment,
    Subject,
    Exam,
    ExamSubject,
    Grade,
    Mark,
    GraceMark,
    SupplementaryExam,
    ResultHistory,
)

from .serializers import (
    AcademicYearSerializer,
    SchoolClassSerializer,
    SectionSerializer,
    StudentSerializer,
    StudentEnrollmentSerializer,
    SubjectSerializer,
    ExamSerializer,
    ExamSubjectSerializer,
    GradeSerializer,
    MarkSerializer,
    GraceMarkSerializer,
    SupplementaryExamSerializer,
    ResultHistorySerializer,
)


class AcademicYearViewSet(viewsets.ModelViewSet):
    queryset = AcademicYear.objects.all()
    serializer_class = AcademicYearSerializer


class SchoolClassViewSet(viewsets.ModelViewSet):
    queryset = SchoolClass.objects.all()
    serializer_class = SchoolClassSerializer


class SectionViewSet(viewsets.ModelViewSet):
    queryset = Section.objects.all()
    serializer_class = SectionSerializer


class StudentViewSet(viewsets.ModelViewSet):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer


class StudentEnrollmentViewSet(viewsets.ModelViewSet):
    queryset = StudentEnrollment.objects.all()
    serializer_class = StudentEnrollmentSerializer


class SubjectViewSet(viewsets.ModelViewSet):
    queryset = Subject.objects.all()
    serializer_class = SubjectSerializer


class ExamViewSet(viewsets.ModelViewSet):
    queryset = Exam.objects.all()
    serializer_class = ExamSerializer


class ExamSubjectViewSet(viewsets.ModelViewSet):
    queryset = ExamSubject.objects.all()
    serializer_class = ExamSubjectSerializer


class GradeViewSet(viewsets.ModelViewSet):
    queryset = Grade.objects.all()
    serializer_class = GradeSerializer


class MarkViewSet(viewsets.ModelViewSet):
    queryset = Mark.objects.all()
    serializer_class = MarkSerializer


class GraceMarkViewSet(viewsets.ModelViewSet):
    queryset = GraceMark.objects.all()
    serializer_class = GraceMarkSerializer


class SupplementaryExamViewSet(viewsets.ModelViewSet):
    queryset = SupplementaryExam.objects.all()
    serializer_class = SupplementaryExamSerializer


class ResultHistoryViewSet(viewsets.ModelViewSet):
    queryset = ResultHistory.objects.all()
    serializer_class = ResultHistorySerializer

@api_view(["POST"])
def calculate_results(request):

    marks = Mark.objects.all()

    for mark in marks:
        calculate_result(mark)
        mark.save()

    return Response({
        "message": "Results calculated successfully."
    })

@api_view(["POST"])
def publish_results(request):
    Mark.objects.update(published=True)

    return Response({
        "message": "Results published successfully."
    })


@api_view(["GET"])
def student_result(request, student_id):
    student = get_object_or_404(Student, id=student_id)

    marks = Mark.objects.filter(student=student)

    subjects = []
    total = 0

    for mark in marks:
        total += mark.total_marks
        subjects.append({
            "subject": mark.subject.name,
            "marks": mark.total_marks,
            "grade": mark.grade,
            "status": mark.status,
            "published": mark.published
        })

    percentage = total / len(subjects) if subjects else 0

    return Response({
        "student": f"{student.first_name} {student.last_name}",
        "subjects": subjects,
        "total": total,
        "percentage": round(percentage, 2)
    })