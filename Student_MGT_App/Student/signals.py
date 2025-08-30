from django.dispatch import receiver
from django.db.models.signals import post_save, post_delete
from django.db.models import Avg
from .models import Grade, StudentGPA

@receiver([post_save, post_delete], sender=Grade)
def update_student_gpa(sender, instance, **kwargs):
    student = instance.student
    grades = Grade.objects.filter(student=student)
    avg_marks = grades.aggregate(Avg('marks')) or 0.0

    if avg_marks >=80:
            gpa = 4.0
    elif avg_marks >=70:
            gpa = 3.5
    elif avg_marks >=60:
            gpa = 3.0
    elif avg_marks >=50:
            gpa = 2.5
    elif avg_marks >=40:
            gpa = 2.0
    else:
            gpa = 0.0

    StudentGPA.objects.update_or_create(
        student=student,
        
        defaults={'gpa': gpa}
    )