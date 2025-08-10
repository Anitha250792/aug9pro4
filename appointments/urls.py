from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('schedule/', views.schedule_appointment, name='schedule_appointment'),
    path('upload-test-result/', views.upload_test_result, name='upload_test_result'),
]
