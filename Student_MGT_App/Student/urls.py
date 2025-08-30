from django.urls import path
from Student import views

urlpatterns = [
    # Student URLs
    path('', views.StudentListCreateView.as_view(), name='student-list-create'),
    path('<int:pk>/', views.StudentDetailView.as_view(), name='student-detail'),
    path('<int:student_id>/grades/', views.StudentGradesView.as_view(), name='student-grades'),
    path('<int:student_id>/gpa/', views.StudentGPACalculateView.as_view(), name='student-gpa'),
    
    # Subject URLs
    path('subjects/', views.SubjectListCreateView.as_view(), name='subject-list-create'),
    path('subjects/<int:pk>/', views.SubjectDetailView.as_view(), name='subject-detail'),
    
    # Grade URLs
    path('grades/', views.GradeListCreateView.as_view(), name='grade-list-create'),
    path('grades/<int:pk>/', views.GradeDetailView.as_view(), name='grade-detail'),
    
    # StudentGPA URLs
    path('student-gpas/', views.StudentGPAListView.as_view(), name='studentgpa-list'),
    path('student-gpas/<int:pk>/', views.StudentGPADetailView.as_view(), name='studentgpa-detail'),
]
