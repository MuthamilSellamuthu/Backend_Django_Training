from django.urls import path
from .views import student_api
from .views import*
urlpatterns = [
    path('student/', student_api),
    path('student/<int:id>/',student_detail),
    path('mongo-students/', mongo_students)
]