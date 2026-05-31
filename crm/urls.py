from django.urls import path
from . import views

urlpatterns = [
    path('', views.create_course, name='create_course'),
    path('create-homework', views.create_homework, name='create_homework'),
]