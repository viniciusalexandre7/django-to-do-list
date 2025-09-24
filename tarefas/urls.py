from django.urls import path
from . import views

app_name = "to_do_list"

urlpatterns = [
    path("", views.index, name="index"),
]
