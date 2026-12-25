from rest_framework import serializers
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


class AcademicYearSerializer(serializers.ModelSerializer):
    class Meta:
        model = AcademicYear
        fields = "__all__"


class SchoolClassSerializer(serializers.ModelSerializer):
    class Meta:
        model = SchoolClass
        fields = "__all__"


class SectionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Section
        fields = "__all__"


class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = "__all__"


class StudentEnrollmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = StudentEnrollment
        fields = "__all__"


class SubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subject
        fields = "__all__"


class ExamSerializer(serializers.ModelSerializer):
    class Meta:
        model = Exam
        fields = "__all__"


class ExamSubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExamSubject
        fields = "__all__"


class GradeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Grade
        fields = "__all__"


class MarkSerializer(serializers.ModelSerializer):
    class Meta:
        model = Mark
        fields = "__all__"


class GraceMarkSerializer(serializers.ModelSerializer):
    class Meta:
        model = GraceMark
        fields = "__all__"


class SupplementaryExamSerializer(serializers.ModelSerializer):
    class Meta:
        model = SupplementaryExam
        fields = "__all__"


class ResultHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ResultHistory
        fields = "__all__"