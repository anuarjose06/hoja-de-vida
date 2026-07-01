from django.shortcuts import render, redirect
from .models import Contactar

# Create your views here.


def home(request):
    return render(request,'index.html')


def perfil(request):
    return render(request,'perfil.html')


def experiencia_a(request):
    return render(request, 'experiencia_a.html')


def experiencia_l(request):
    return render(request, 'experiencia_l.html')


def hoobies(request):
    return render(request, 'hoobies.html')


def contactar(request):

    mensaje = ""

    if request.method == "POST":

        nombre = request.POST.get("nombre")
        correo = request.POST.get("correo")
        telefono = request.POST.get("telefono")
        opinion = request.POST.get("opinion")

        try:
            Contactar.objects.create(
                nombre=nombre,
                correo=correo,
                telefono=telefono,
                opinion=opinion
            )

            mensaje = "✅ Su contacto fue registrado correctamente."

        except Exception:
            mensaje = "❌ Ocurrió un error al registrar el contacto."

    return render(
        request,
        "contactar.html",
        {"mensaje": mensaje}
    )



