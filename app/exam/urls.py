# exam/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('submit-exam/', views.submit_exam),
    path('exam-results/<int:student_id>/<int:exam_id>/', views.exam_results),
]
