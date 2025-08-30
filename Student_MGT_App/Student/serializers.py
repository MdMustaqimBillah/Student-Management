from .models  import Student, Subject, Grade, StudentGPA
from rest_framework import serializers


class StudentSerializer(serializers.ModelSerializer):
    full_name = serializers.ReadOnlyField()
    class Meta:
        model = Student
        fields = ['id', 'first_name', 'last_name','email', 'date_of_birth', 'full_name']

class SubjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Subject
        fields = ['id', 'subject_name', 'code']

class GradeSerializer(serializers.ModelSerializer):
    student = serializers.CharField(source='student.full_name', read_only=True)
    subject = serializers.CharField(source='subject.subject_name', read_only=True)
    subject_code = serializers.CharField(source='subject.code', read_only=True)

    class Meta:
        model = Grade
        fields = ['id', 'student', 'subject','subject_code', 'marks', 'grade']


class StudentGPASerializer(serializers.ModelSerializer):
    student = serializers.CharField(source='student.full_name', read_only=True)
    gpa = serializers.FloatField(read_only=True)

    class Meta:
        model = StudentGPA
        fields = ['id', 'student', 'gpa']