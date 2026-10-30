from django.core.exceptions import ValidationError


def validar_isbn13(valor):
    """
    Comprueba que un ISBN tenga 13 dígitos,
    comience con 978 o 979 y tenga un dígito
    de control correcto.
    """

    if not valor.isdigit() or len(valor) != 13:
        raise ValidationError(
            "El ISBN debe contener exactamente 13 dígitos."
        )

    if not valor.startswith(("978", "979")):
        raise ValidationError(
            "El ISBN-13 debe comenzar con 978 o 979."
        )

    suma = sum(
        int(digito) * (1 if posicion % 2 == 0 else 3)
        for posicion, digito in enumerate(valor[:12])
    )

    digito_control = (10 - suma % 10) % 10

    if digito_control != int(valor[-1]):
        raise ValidationError(
            "El ISBN-13 no es válido. Comprueba su dígito de control."
        )
