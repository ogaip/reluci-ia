from django.shortcuts import render
from .forms import ProductForm
from .services import generar_contenido

# Create your views here.


def inicio(request):
    resultado = None
    error = None
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            resultado = generar_contenido(form.cleaned_data)
    else:
        form = ProductForm()

    return render(
        request,
        "generador/inicio.html",
        {
            "form": form,
            "resultado": resultado,
            "error": error,
        },
    )
