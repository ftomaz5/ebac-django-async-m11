from django.contrib import admin
from django.urls import path

from .views import calcular

urlpatterns = [
    path("admin/", admin.site.urls),
    path("calcular/", calcular, name="calcular"),
]
