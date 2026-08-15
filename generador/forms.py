from django import forms


class ProductForm(forms.Form):
    nombre = forms.CharField(
        max_length=100,
        label="Nombre del producto",
    )
    codigo = forms.CharField(
        max_length=100,
        label="Código del producto",
    )
    precio = forms.IntegerField(
        label="Precio en Guaranies",
        min_value=0
    )
    categoria = forms.CharField(
        max_length=100,
        label="Categoría del producto",
    )
    caracteristicas = forms.CharField(
        label="Características del producto",
        widget=forms.Textarea(
            attrs={
                "rows": 5,
                "placeholder": (
                    "Ejemplo: corta verduras rápidamente, "
                    "incluye diferentes cuchillas..."
                )
            }
        )
    )
