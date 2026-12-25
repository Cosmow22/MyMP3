from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.add_music, name='add_music'),
    path("upload/", views.upload_music, name="upload_music"),
]