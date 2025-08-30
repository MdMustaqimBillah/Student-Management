from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator

# Create your models here.

class Student(models.Model):
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    email = models.EmailField(unique=True)
    date_of_birth = models.DateField()
    created_at = models.DateField(auto_now_add=True)


    class Meta:
        ordering = ['last_name', 'first_name']

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"



class Subject(models.Model):
    subject_name  = models.CharField(max_length=100)
    code = models.CharField(max_length=10, unique=True)

    def __str__(self):
        return f'{self.code} - {self.subject}'
    

class Grade(models.Model):
    GRADE_CHOICES = [
        ('A+', 'A+'),
        ('A', 'A'),
        ('A-', 'A-'),
        ('B', 'B'),
        ('C', 'C'),
        ('D', 'D'),
        ('F', 'F'),
    ]

    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='grades')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    marks = models.DecimalField(validators=(MinValueValidator(0), MaxValueValidator(100)), decimal_places=2, max_digits=5)
    grade = models.CharField(max_length=2, choices=GRADE_CHOICES)

    class Meta:
        unique_together = ('student', 'subject')

    def __str__(self):
        return f'{self.student.full_name} got {self.grade} on {self.subject.subject_name}'
    
    def save(self, *args, **kwargs):
        if self.marks >= 80:
            self.grade = 'A+'
        elif self.marks >= 70:
            self.grade = 'A'
        elif self.marks >= 60:
            self.grade = 'A-'
        elif self.marks >= 50:
            self.grade = 'B'
        elif self.marks >= 40:
            self.grade = 'C'
        else:
            self.grade = 'F'
        super().save(*args, **kwargs)


class StudentGPA(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE, related_name='gpa')
    gpa = models.DecimalField(max_digits=3, decimal_places=2, validators=[MinValueValidator(0.0), MaxValueValidator(4.0)])

    def __str__(self):
        return f'{self.student.full_name} - GPA: {self.gpa}'