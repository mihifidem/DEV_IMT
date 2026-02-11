from django.urls import path
from .views import home, servicios, cursos, contacto, sobre_mi

urlpatterns = [
    path("", home, name="home"),
    path("servicios/", servicios, name="servicios"),
    path("cursos/", cursos, name="cursos"),
    path("contactar/", contacto, name="contacto"),
    path("sobre-mi/", sobre_mi, name="sobre_mi"),
]
