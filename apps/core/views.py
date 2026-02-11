def sobre_mi(request):
    return render(request, "core/sobre_mi.html")
from django.shortcuts import render


def home(request):
    return render(request, "core/home.html")

def servicios(request):
    return render(request, "core/servicios.html")

def cursos(request):
    return render(request, "core/cursos.html")

def contacto(request):
    return render(request, "core/contacto.html")
