
from . import views
from django.urls import path





urlpatterns = [
    path("", views.post_list, name="post_list"),
    path("post_create/", views.post_create, name="post_create"),  # ← במקום addFile
    path("p/<uslug:slug>/", views.post_detail, name="post_detail"),
    path("p/<slug:slug>/delete/", views.post_delete, name="post_delete"),
    ]