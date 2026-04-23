from django.urls import path
from .views import UserMeView, UserCreateView

urlpatterns = [
    path('me/', UserMeView.as_view()),
    path('create/', UserCreateView.as_view()),
]