
from . import views
from django.urls import path





urlpatterns = [
    path('', views.homePage),
    path('addFile', views.addFile),
]