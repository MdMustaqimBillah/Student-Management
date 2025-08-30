from django.contrib import admin
from .models import Student, Subject, Grade, StudentGPA
# Register your models here.

class StudentAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'email', 'date_of_birth', )
    list_filter = ('created_at','date_of_birth')
    search_fields = ('first_name', 'last_name', 'email')
    ordering = ('last_name', 'first_name')

class SubjectAdmin(admin.ModelAdmin):
    list_display = ('subject_name', 'code')
    search_fields = ('subject_name', 'code')
    ordering = ('subject_name',)

class GradeAdmin(admin.ModelAdmin):
    list_display = ('student', 'subject', 'marks', 'grade')
    list_filter = ('grade', 'subject')
    search_fields = ('student__last_name', 'subject__subject_name','student__first_name')
    ordering = ('student__first_name','student__last_name')

class StudentGPAAdmin(admin.ModelAdmin):
    list_display = ('student', 'gpa')
    search_fields = ('student__last_name', 'student__first_name')
    ordering = ('-gpa',)


admin.site.register(Student,StudentAdmin)
admin.site.register(Subject,SubjectAdmin)
admin.site.register(Grade,GradeAdmin)
admin.site.register(StudentGPA,StudentGPAAdmin)