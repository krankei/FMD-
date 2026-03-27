from django.urls import path
from . import views as views
urlpatterns = [
    path('', views.discover, name='discover'),
]