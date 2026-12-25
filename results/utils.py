from .models import Grade, GraceMark


def calculate_result(mark):
    if mark.absent:
        mark.total_marks = 0
        mark.grade = "AB"
        mark.status = "FAIL"
        return mark

    total = mark.marks_obtained or 0

    grace = GraceMark.objects.filter(mark=mark).first()
    if grace:
        total += grace.grace_marks

    mark.total_marks = total

    grade = Grade.objects.filter(
        min_marks__lte=total,
        max_marks__gte=total
    ).first()

    if grade:
        mark.grade = grade.grade
    else:
        mark.grade = "F"

    mark.status = "PASS" if total >= 35 else "FAIL"

    return mark