from django.urls import path
from . import views

urlpatterns = [
    path('', views.save_login, name='save_login'),
]
