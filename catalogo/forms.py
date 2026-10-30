from django import forms

from .models import Libro, Categoria


class LibroForm(forms.ModelForm):

    class Meta:
        model = Libro

        fields = [
            "titulo",
            "portada",
            "autor",
            "isbn",
            "editorial",
            "anio_publicacion",
            "descripcion",
            "categoria",
            "cantidad_total",
            "cantidad_disponible",
        ]

        widgets = {
            "titulo": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Nombre del libro",
            }),

            "portada": forms.ClearableFileInput(attrs={
                "class": "form-control",
            }),

            "autor": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Nombre del autor",
            }),

            "isbn": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Código ISBN",
            }),

            "editorial": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Editorial",
            }),

            "anio_publicacion": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Año de publicación",
            }),

            "descripcion": forms.Textarea(attrs={
                "class": "form-control",
                "placeholder": "Descripción del libro",
                "rows": 4,
            }),

            "categoria": forms.Select(attrs={
                "class": "form-select",
            }),

            "cantidad_total": forms.NumberInput(attrs={
                "class": "form-control",
                "min": 0,
            }),

            "cantidad_disponible": forms.NumberInput(attrs={
                "class": "form-control",
                "min": 0,
            }),
        }

    def clean(self):
        datos = super().clean()

        total = datos.get("cantidad_total")
        disponible = datos.get("cantidad_disponible")

        if total is not None and disponible is not None:
            if disponible > total:
                self.add_error(
                    "cantidad_disponible",
                    "La cantidad disponible no puede superar el total de ejemplares."
                )

        return datos


class CategoriaForm(forms.ModelForm):

    class Meta:
        model = Categoria

        fields = [
            "nombre",
            "descripcion",
        ]

        widgets = {
            "nombre": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Nombre de la categoría",
            }),

            "descripcion": forms.Textarea(attrs={
                "class": "form-control",
                "placeholder": "Describe brevemente esta categoría",
                "rows": 4,
            }),
        }