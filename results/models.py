from django.db import models
from django.core.exceptions import ValidationError
from django.db.models.signals import pre_save
from django.dispatch import receiver

class AcademicYear(models.Model):
    year = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return self.year


class SchoolClass(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Section(models.Model):
    name = models.CharField(max_length=10)

    def __str__(self):
        return self.name


class Student(models.Model):
    admission_no = models.CharField(max_length=20, unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    date_of_birth = models.DateField()
    gender = models.CharField(max_length=10)

    def __str__(self):
        return f"{self.admission_no} - {self.first_name} {self.last_name}"


class StudentEnrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    academic_year = models.ForeignKey(AcademicYear, on_delete=models.CASCADE)
    school_class = models.ForeignKey(SchoolClass, on_delete=models.CASCADE)
    section = models.ForeignKey(Section, on_delete=models.CASCADE)
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.student} - {self.school_class}-{self.section}"


class Subject(models.Model):
    name = models.CharField(max_length=100)
    code = models.CharField(max_length=20, unique=True)

    def __str__(self):
        return self.name


class Exam(models.Model):
    name = models.CharField(max_length=100)
    academic_year = models.ForeignKey(AcademicYear, on_delete=models.CASCADE)
    exam_date = models.DateField()

    def __str__(self):
        return self.name


class ExamSubject(models.Model):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    maximum_marks = models.IntegerField()

    class Meta:
        unique_together = ('exam', 'subject')

    def __str__(self):
        return f"{self.exam} - {self.subject}"


class Grade(models.Model):
    grade = models.CharField(max_length=5)
    min_marks = models.IntegerField()
    max_marks = models.IntegerField()

    def __str__(self):
        return self.grade


class Mark(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)

    marks_obtained = models.FloatField(null=True, blank=True)
    absent = models.BooleanField(default=False)
    published = models.BooleanField(default=False)

    total_marks = models.FloatField(default=0)
    grade = models.CharField(max_length=5, blank=True)

    status = models.CharField(
        max_length=20,
        choices=[
            ("PASS", "PASS"),
            ("FAIL", "FAIL"),
        ],
        default="PASS",
    )

    def clean(self):
        if self.absent and self.marks_obtained:
            raise ValidationError(
                "Absent students cannot have marks."
            )

        if (
            self.marks_obtained is not None
            and self.marks_obtained < 0
        ):
            raise ValidationError(
                "Marks cannot be negative."
            )

    class Meta:
        unique_together = ("student", "exam", "subject")

    def __str__(self):
        return f"{self.student} - {self.subject}"

    class Meta:
        unique_together = ("student", "exam", "subject")

    def __str__(self):
        return f"{self.student} - {self.subject}"


class GraceMark(models.Model):
    mark = models.ForeignKey(Mark, on_delete=models.CASCADE)
    grace_marks = models.FloatField()
    reason = models.CharField(max_length=255)

    def __str__(self):
        return self.reason


class SupplementaryExam(models.Model):
    mark = models.ForeignKey(Mark, on_delete=models.CASCADE)
    supplementary_marks = models.FloatField()

    def __str__(self):
        return f"Supplementary - {self.mark}"


class ResultHistory(models.Model):
    mark = models.ForeignKey(Mark, on_delete=models.CASCADE)
    old_marks = models.FloatField()
    new_marks = models.FloatField()
    updated_at = models.DateTimeField(auto_now_add=True)
    reason = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.mark} - {self.updated_at}"


@receiver(pre_save, sender=Mark)
def create_history(sender, instance, **kwargs):

    if not instance.pk:
        return

    old = Mark.objects.get(pk=instance.pk)

    if old.marks_obtained != instance.marks_obtained:

        ResultHistory.objects.create(
            mark=old,
            old_marks=old.marks_obtained,
            new_marks=instance.marks_obtained,
            reason="Updated"
        )