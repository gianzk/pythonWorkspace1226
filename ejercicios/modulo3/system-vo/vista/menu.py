import os

print('ruta2', os.getcwd())
def callMenu():
    msgOpciones= """
        Bienvenido sistema datux
        1.Crear usuario
        2.Crear archivo
        3.Registrar Usuario
        4.Salir
    """
    print(msgOpciones)
    opcion = input("ingrese la opcion")
    return opcion