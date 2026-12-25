from django.contrib import admin
from .models import *

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("admission_no", "first_name", "last_name", "gender")
    search_fields = ("admission_no", "first_name", "last_name")


@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ("code", "name")
    search_fields = ("code", "name")


@admin.register(Mark)
class MarkAdmin(admin.ModelAdmin):
    list_display = (
        "student",
        "subject",
        "exam",
        "marks_obtained",
        "total_marks",
        "grade",
        "status",
        "published",
    )

    list_filter = (
        "published",
        "status",
        "exam",
    )

    search_fields = (
        "student__first_name",
        "student__last_name",
    )


admin.site.register(AcademicYear)
admin.site.register(SchoolClass)
admin.site.register(Section)
admin.site.register(StudentEnrollment)
admin.site.register(Exam)
admin.site.register(ExamSubject)
admin.site.register(Grade)
admin.site.register(GraceMark)
admin.site.register(SupplementaryExam)
admin.site.register(ResultHistory)