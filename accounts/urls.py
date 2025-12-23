from django.urls import path
from .views import RegisterView, ProfileView, AdminView
urlpatterns = [
path('register/', RegisterView.as_view()),
path('profile/', ProfileView.as_view()),
path('admin/', AdminView.as_view()),
]