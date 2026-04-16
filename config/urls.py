from django.contrib import admin
from django.http import HttpRequest, HttpResponse
from django.urls import path


def home(_: HttpRequest) -> HttpResponse:
    return HttpResponse("Proyecto Django creado correctamente.")


urlpatterns = [
    path("", home, name="home"),
    path("admin/", admin.site.urls),
]

