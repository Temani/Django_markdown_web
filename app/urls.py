
from . import views
from django.urls import path





urlpatterns = [
    path("", views.homePage, name="home"),
    path("new/", views.addFile, name="add_file"),
    path("view/<path:name>/", views.view_file, name="view_file"),
]