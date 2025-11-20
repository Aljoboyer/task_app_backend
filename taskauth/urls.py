from django.urls import path
from . import views

urlpatterns = [
    path('login/', views.Login),
    path('register/', views.Create_User),
]
