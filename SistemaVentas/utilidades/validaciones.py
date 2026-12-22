def validar_texto(mensaje):
    """Solicita y valida que el texto no esté vacío"""
    while True:
        texto = input(f"{mensaje}: ").strip()
        if texto:
            return texto
        print("⚠ El campo no puede estar vacío")


def validar_numero_positivo(mensaje):
    """Solicita y valida un número decimal positivo"""
    while True:
        try:
            numero = float(input(f"{mensaje}: "))
            if numero > 0:
                return numero
            print("⚠ Debe ingresar un número mayor a cero")
        except ValueError:
            print("⚠ Debe ingresar un número válido")


def validar_entero_positivo(mensaje):
    """Solicita y valida un número entero positivo"""
    while True:
        try:
            numero = int(input(f"{mensaje}: "))
            if numero >= 0:
                return numero
            print("⚠ Debe ingresar un número entero positivo o cero")
        except ValueError:
            print("⚠ Debe ingresar un número entero válido")