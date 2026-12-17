import re

PATRON_CORREO = re.compile(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$")


def es_correo_valido(correo: str) -> bool:
    return bool(PATRON_CORREO.match(correo.strip()))

email=input("ingrese su correo")

if es_correo_valido(email):
    print("el correo es valido")
else:
    print("el correo no es valido")